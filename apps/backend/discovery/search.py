from __future__ import annotations

import hashlib
import io
import json
import logging
import math
import time
from collections.abc import Iterable
from dataclasses import dataclass
from difflib import SequenceMatcher
from typing import Any

from django.conf import settings
from django.db.models import Q
from django.utils import timezone
from opensearchpy import OpenSearch, helpers
from PIL import Image, ImageStat, UnidentifiedImageError

from catalog.models import (
    SKU,
    Brand,
    CatalogName,
    CatalogProjection,
    CatalogRevision,
    Category,
    MediaAsset,
    Product,
)

from .models import QuerySuggestion, SearchIndexRun, SynonymRule
from .normalization import normalize_query

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class SearchResponse:
    query: str
    normalized_query: str
    corrected_query: str | None
    count: int
    results: list[dict[str, Any]]
    facets: dict[str, list[dict[str, Any]]]
    backend: str
    degraded: bool
    took_ms: int
    capabilities: dict[str, bool]


def synonym_expansions(query: str, locale: str = "fa-IR") -> list[str]:
    normalized = normalize_query(query)
    expanded = {normalized}
    for rule in SynonymRule.objects.filter(locale=locale, status=SynonymRule.Status.ACTIVE):
        values = {rule.normalized_canonical, *rule.normalized_terms}
        if normalized in values:
            expanded.update(str(value) for value in values)
        else:
            for value in values:
                if value and value in normalized:
                    expanded.add(normalized.replace(str(value), rule.normalized_canonical))
    return sorted(value for value in expanded if value)


def corrected_query(query: str, locale: str = "fa-IR") -> str | None:
    """Return an editorial typo correction, never a synonym or transliteration."""
    normalized = normalize_query(query)
    if not normalized:
        return None
    rules = SynonymRule.objects.filter(
        locale=locale,
        status=SynonymRule.Status.ACTIVE,
        kind=SynonymRule.Kind.TYPO,
    )
    for rule in rules:
        if normalized != rule.normalized_canonical and normalized in rule.normalized_terms:
            return rule.canonical
    return None


def _localized_text(value: Any, locale: str = "fa-IR") -> str:
    if not isinstance(value, dict):
        return str(value or "")
    preferred = "fa" if locale.lower().startswith("fa") else "en"
    return str(value.get(preferred) or value.get("fa") or value.get("en") or "")


def index_mapping() -> dict[str, Any]:
    return {
        "settings": {
            "number_of_shards": 1,
            "number_of_replicas": 0,
            "analysis": {
                "char_filter": {
                    "zwnj_to_space": {"type": "mapping", "mappings": ["\\u200C=>\\u0020"]}
                },
                "filter": {
                    "autocomplete_filter": {
                        "type": "edge_ngram",
                        "min_gram": 2,
                        "max_gram": 20,
                    }
                },
                "analyzer": {
                    "fa_text": {
                        "type": "custom",
                        "tokenizer": "standard",
                        "char_filter": ["zwnj_to_space"],
                        "filter": [
                            "lowercase",
                            "decimal_digit",
                            "arabic_normalization",
                            "persian_normalization",
                        ],
                    },
                    "fa_autocomplete": {
                        "type": "custom",
                        "tokenizer": "standard",
                        "char_filter": ["zwnj_to_space"],
                        "filter": [
                            "lowercase",
                            "decimal_digit",
                            "arabic_normalization",
                            "persian_normalization",
                            "autocomplete_filter",
                        ],
                    },
                },
            },
        },
        "mappings": {
            "dynamic": False,
            "properties": {
                "id": {"type": "keyword"},
                "slug": {"type": "keyword"},
                "name": {
                    "type": "text",
                    "analyzer": "fa_text",
                    "fields": {
                        "autocomplete": {
                            "type": "text",
                            "analyzer": "fa_autocomplete",
                            "search_analyzer": "fa_text",
                        },
                        "raw": {"type": "keyword", "ignore_above": 300},
                    },
                },
                "aliases": {"type": "text", "analyzer": "fa_text"},
                "brand_name": {"type": "text", "analyzer": "fa_text"},
                "brand_slug": {"type": "keyword"},
                "category_name": {"type": "text", "analyzer": "fa_text"},
                "category_slug": {"type": "keyword"},
                "category_path": {"type": "keyword"},
                "description": {"type": "text", "analyzer": "fa_text"},
                "ingredients": {"type": "text", "analyzer": "fa_text"},
                "gtins": {"type": "keyword"},
                "attributes_text": {"type": "text", "analyzer": "fa_text"},
                "attributes": {"type": "flat_object"},
                "attribute_pairs": {
                    "type": "nested",
                    "properties": {
                        "code": {"type": "keyword"},
                        "value": {"type": "keyword"},
                    },
                },
                "lifecycle": {"type": "keyword"},
                "country": {"type": "keyword"},
                "published_at": {"type": "date"},
                "quality_score": {"type": "float"},
                "popularity": {"type": "float"},
                "rating": {"type": "float"},
                "price_min": {"type": "scaled_float", "scaling_factor": 100},
                "in_stock": {"type": "boolean"},
                "seller_ids": {"type": "keyword"},
                "fastest_shipping_hours": {"type": "integer"},
                "sponsored": {"type": "boolean"},
                "document": {"type": "object", "enabled": False},
            },
        },
    }


def projection_to_index_document(projection: CatalogProjection) -> dict[str, Any]:
    document = dict(projection.document)
    entity_id = str(document.get("id", projection.entity_id))
    from marketplace.services import commerce_summary

    commerce = commerce_summary([entity_id]).get(entity_id, {})
    document.update(
        {
            "commerce": commerce,
            "price_min": commerce.get("price_min"),
            "in_stock": commerce.get("in_stock"),
            "seller_count": commerce.get("seller_count", 0),
            "offer_count": commerce.get("offer_count", 0),
            "fastest_shipping_hours": commerce.get("fastest_shipping_hours"),
        }
    )
    aliases = list(
        CatalogName.objects.filter(
            entity_type=CatalogRevision.EntityType.PRODUCT,
            entity_id=projection.entity_id,
            status__in=("approved", "published"),
        ).values_list("value", flat=True)
    )
    ingredients: list[str] = []
    for formula in document.get("formulas", []):
        for item in formula.get("ingredients", []):
            ingredients.extend([str(item.get("inci", "")), str(item.get("name_fa", ""))])
    skus = document.get("skus", [])
    attributes = document.get("attributes", {})
    attribute_pairs = []
    for code, raw_value in attributes.items():
        values = raw_value if isinstance(raw_value, list) else [raw_value]
        attribute_pairs.extend(
            {"code": str(code), "value": str(value)}
            for value in values
            if isinstance(value, (str, int, float, bool))
        )
    return {
        "id": entity_id,
        "slug": document.get("slug", ""),
        "name": document.get("name", ""),
        "aliases": aliases,
        "brand_name": " ".join(
            filter(
                None,
                [document.get("brand", {}).get("name"), document.get("brand", {}).get("name_fa")],
            )
        ),
        "brand_slug": document.get("brand", {}).get("slug", ""),
        "category_name": document.get("category", {}).get("name", ""),
        "category_slug": document.get("category", {}).get("slug", ""),
        "category_path": document.get("category", {}).get("path", ""),
        "description": " ".join(str(value) for value in document.get("description", {}).values()),
        "ingredients": ingredients,
        "gtins": [str(item.get("gtin", "")) for item in skus if item.get("gtin")],
        "attributes_text": json.dumps(attributes, ensure_ascii=False),
        "attributes": attributes,
        "attribute_pairs": attribute_pairs,
        "lifecycle": document.get("lifecycle", ""),
        "country": attributes.get("country_of_origin", ""),
        "published_at": document.get("published_at"),
        "quality_score": float(document.get("quality_score", 1.0)),
        "popularity": document.get("popularity"),
        "rating": document.get("rating"),
        "price_min": document.get("price_min"),
        "in_stock": document.get("in_stock"),
        "seller_ids": ["present"] if commerce.get("seller_count", 0) else [],
        "fastest_shipping_hours": document.get("fastest_shipping_hours"),
        "sponsored": bool(document.get("sponsored", False)),
        "document": document,
    }


def _client() -> OpenSearch:
    return OpenSearch(
        hosts=[settings.OPENSEARCH_URL],
        timeout=settings.SEARCH_REQUEST_TIMEOUT_SECONDS,
        max_retries=0,
        retry_on_timeout=False,
    )


def _filter_document(document: dict[str, Any], filters: dict[str, Any]) -> bool:
    brand = str(filters.get("brand", ""))
    category = str(filters.get("category", ""))
    lifecycle = str(filters.get("lifecycle", ""))
    country = str(filters.get("country", ""))
    if brand and document.get("brand", {}).get("slug") != brand:
        return False
    if category and document.get("category", {}).get("slug") != category:
        return False
    if lifecycle and document.get("lifecycle") != lifecycle:
        return False
    if country and document.get("attributes", {}).get("country_of_origin") != country:
        return False
    ingredients = " ".join(
        f"{item.get('inci', '')} {item.get('name_fa', '')}"
        for formula in document.get("formulas", [])
        for item in formula.get("ingredients", [])
    ).lower()
    include = filters.get("ingredient_include", [])
    exclude = filters.get("ingredient_exclude", [])
    if isinstance(include, str):
        include = [include]
    if isinstance(exclude, str):
        exclude = [exclude]
    if any(normalize_query(str(item)) not in normalize_query(ingredients) for item in include):
        return False
    if any(normalize_query(str(item)) in normalize_query(ingredients) for item in exclude):
        return False
    attributes = filters.get("attributes", {})
    if isinstance(attributes, dict):
        for key, expected in attributes.items():
            actual = document.get("attributes", {}).get(key)
            if isinstance(actual, list):
                if str(expected) not in {str(item) for item in actual}:
                    return False
            elif str(actual) != str(expected):
                return False
    if filters.get("in_stock") is True and document.get("in_stock") is not True:
        return False
    price = document.get("price_min")
    if filters.get("min_price") is not None and (
        price is None or float(price) < float(filters["min_price"])
    ):
        return False
    if filters.get("max_price") is not None and (
        price is None or float(price) > float(filters["max_price"])
    ):
        return False
    return True


def _searchable_text(document: dict[str, Any], aliases: Iterable[str]) -> str:
    values: list[str] = [
        str(document.get("name", "")),
        str(document.get("brand", {}).get("name", "")),
        str(document.get("brand", {}).get("name_fa", "")),
        str(document.get("category", {}).get("name", "")),
        *aliases,
    ]
    values.extend(str(value) for value in document.get("description", {}).values())
    values.extend(str(value) for value in document.get("attributes", {}).values())
    for formula in document.get("formulas", []):
        for ingredient in formula.get("ingredients", []):
            values.extend([str(ingredient.get("inci", "")), str(ingredient.get("name_fa", ""))])
    for sku in document.get("skus", []):
        values.extend(
            [
                str(sku.get("gtin", "")),
                str(sku.get("mpn", "")),
                str(sku.get("code", "")),
                str(sku.get("shade_name", "")),
            ]
        )
    return normalize_query(" ".join(values))


def _score_document(
    document: dict[str, Any], aliases: Iterable[str], expansions: list[str]
) -> float:
    if not expansions:
        return 1.0
    haystack = _searchable_text(document, aliases)
    haystack_tokens = set(haystack.split())
    name = normalize_query(str(document.get("name", "")))
    best = 0.0
    for query in expansions:
        if query == name:
            best = max(best, 100.0)
        if name.startswith(query):
            best = max(best, 80.0)
        if query in haystack and (len(query) >= 3 or query in haystack_tokens):
            best = max(best, 60.0 + min(len(query), 20))
        tokens = [token for token in query.split() if token]
        coverage = sum(token in haystack_tokens for token in tokens) / max(len(tokens), 1)
        best = max(best, coverage * 45.0)
        if len(query) >= 4:
            similarity = SequenceMatcher(None, query, name).ratio()
            if similarity >= 0.72:
                best = max(best, similarity * 50.0)
    return best if best >= 30.0 else 0.0


def _facets(documents: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    buckets: dict[str, dict[str, int]] = {
        "brand": {},
        "category": {},
        "lifecycle": {},
        "country": {},
    }
    attribute_buckets: dict[str, dict[str, int]] = {}
    for document in documents:
        values = {
            "brand": str(document.get("brand", {}).get("slug", "")),
            "category": str(document.get("category", {}).get("slug", "")),
            "lifecycle": str(document.get("lifecycle", "")),
            "country": str(document.get("attributes", {}).get("country_of_origin", "")),
        }
        for key, value in values.items():
            if value:
                buckets[key][value] = buckets[key].get(value, 0) + 1
        for key, raw in document.get("attributes", {}).items():
            values_list = raw if isinstance(raw, list) else [raw]
            for value in values_list:
                if isinstance(value, (str, int, float, bool)):
                    group = attribute_buckets.setdefault(str(key), {})
                    text = str(value)
                    group[text] = group.get(text, 0) + 1
    result = {
        key: [{"value": value, "count": count} for value, count in sorted(group.items())]
        for key, group in buckets.items()
    }
    result["attributes"] = [
        {
            "code": code,
            "values": [{"value": value, "count": count} for value, count in sorted(group.items())],
        }
        for code, group in sorted(attribute_buckets.items())
    ]
    return result


def _database_search(
    query: str,
    locale: str,
    filters: dict[str, Any],
    sort: str,
    limit: int,
    offset: int,
) -> SearchResponse:
    start = time.perf_counter()
    expansions = synonym_expansions(query, locale) if query else []
    projections = CatalogProjection.objects.filter(
        target=CatalogProjection.Target.SEARCH,
        entity_type=CatalogRevision.EntityType.PRODUCT,
        status="ready",
    ).order_by("entity_id")[:2000]
    entity_ids = [projection.entity_id for projection in projections]
    from marketplace.services import commerce_summary

    summaries = commerce_summary([str(entity_id) for entity_id in entity_ids])
    alias_map: dict[str, list[str]] = {}
    for entity_id, value in CatalogName.objects.filter(
        entity_type=CatalogRevision.EntityType.PRODUCT,
        entity_id__in=entity_ids,
        status__in=("approved", "published"),
    ).values_list("entity_id", "value"):
        alias_map.setdefault(str(entity_id), []).append(value)
    scored: list[tuple[float, dict[str, Any]]] = []
    for projection in projections:
        document = dict(projection.document)
        commerce = summaries.get(str(projection.entity_id), {})
        document.update(
            {
                "commerce": commerce,
                "price_min": commerce.get("price_min"),
                "in_stock": commerce.get("in_stock"),
                "seller_count": commerce.get("seller_count", 0),
                "offer_count": commerce.get("offer_count", 0),
                "fastest_shipping_hours": commerce.get("fastest_shipping_hours"),
            }
        )
        if not _filter_document(document, filters):
            continue
        score = _score_document(document, alias_map.get(str(projection.entity_id), []), expansions)
        if query and score == 0:
            continue
        item = dict(document)
        item["search_score"] = round(score, 4)
        item["sponsored"] = bool(document.get("sponsored", False))
        scored.append((score, item))
    if sort == "newest":
        scored.sort(key=lambda item: str(item[1].get("published_at", "")), reverse=True)
    elif sort == "price_asc":
        scored.sort(
            key=lambda item: (item[1].get("price_min") is None, item[1].get("price_min") or 0)
        )
    elif sort == "price_desc":
        scored.sort(
            key=lambda item: (item[1].get("price_min") is not None, item[1].get("price_min") or 0),
            reverse=True,
        )
    elif sort == "rating":
        scored.sort(key=lambda item: float(item[1].get("rating", 0)), reverse=True)
    elif sort == "popularity":
        scored.sort(key=lambda item: float(item[1].get("popularity", 0)), reverse=True)
    else:
        scored.sort(key=lambda item: (item[0], str(item[1].get("published_at", ""))), reverse=True)
    all_documents = [item[1] for item in scored]
    return SearchResponse(
        query=query,
        normalized_query=normalize_query(query),
        corrected_query=corrected_query(query, locale),
        count=len(scored),
        results=all_documents[offset : offset + limit],
        facets=_facets(all_documents),
        backend="database_fallback",
        degraded=bool(settings.OPENSEARCH_URL),
        took_ms=round((time.perf_counter() - start) * 1000),
        capabilities={
            "price": any(item.get("price_min") is not None for item in all_documents),
            "inventory": any(item.get("in_stock") is not None for item in all_documents),
            "seller": any(item.get("seller_count", 0) for item in all_documents),
            "rating": any(item.get("rating") is not None for item in all_documents),
            "catalog_facets": True,
        },
    )


def _opensearch_filters(filters: dict[str, Any]) -> list[dict[str, Any]]:
    clauses: list[dict[str, Any]] = []
    mapping = {
        "brand": "brand_slug",
        "category": "category_slug",
        "lifecycle": "lifecycle",
        "country": "country",
        "in_stock": "in_stock",
    }
    for key, field in mapping.items():
        if filters.get(key) not in (None, ""):
            clauses.append({"term": {field: filters[key]}})
    if filters.get("min_price") is not None or filters.get("max_price") is not None:
        price_range: dict[str, Any] = {}
        if filters.get("min_price") is not None:
            price_range["gte"] = filters["min_price"]
        if filters.get("max_price") is not None:
            price_range["lte"] = filters["max_price"]
        clauses.append({"range": {"price_min": price_range}})
    include = filters.get("ingredient_include", [])
    if isinstance(include, str):
        include = [include]
    clauses.extend(
        {"match": {"ingredients": normalize_query(str(value))}}
        for value in include
        if str(value).strip()
    )
    attributes = filters.get("attributes", {})
    if isinstance(attributes, dict):
        for code, value in attributes.items():
            clauses.append(
                {
                    "nested": {
                        "path": "attribute_pairs",
                        "query": {
                            "bool": {
                                "must": [
                                    {"term": {"attribute_pairs.code": str(code)}},
                                    {"term": {"attribute_pairs.value": str(value)}},
                                ]
                            }
                        },
                    }
                }
            )
    return clauses


def _opensearch_search(
    query: str,
    locale: str,
    filters: dict[str, Any],
    sort: str,
    limit: int,
    offset: int,
) -> SearchResponse:
    start = time.perf_counter()
    expansions = synonym_expansions(query, locale)
    should = [
        {
            "multi_match": {
                "query": expanded,
                "fields": [
                    "name^8",
                    "name.autocomplete^5",
                    "aliases^6",
                    "brand_name^4",
                    "category_name^3",
                    "ingredients^3",
                    "attributes_text^2",
                    "description",
                ],
                "fuzziness": "AUTO",
                "prefix_length": 1,
            }
        }
        for expanded in expansions
    ]
    compact_identifier = normalize_query(query).replace(" ", "")
    if compact_identifier:
        should.append({"term": {"gtins": {"value": compact_identifier, "boost": 20}}})
    excluded_ingredients = filters.get("ingredient_exclude", [])
    if isinstance(excluded_ingredients, str):
        excluded_ingredients = [excluded_ingredients]
    query_body: dict[str, Any] = {
        "bool": {
            "filter": _opensearch_filters(filters),
            "must_not": [
                {"match": {"ingredients": normalize_query(str(value))}}
                for value in excluded_ingredients
                if str(value).strip()
            ],
            **(
                {"should": should, "minimum_should_match": 1}
                if query
                else {"must": {"match_all": {}}}
            ),
        }
    }
    sort_map: dict[str, list[Any]] = {
        "newest": [{"published_at": "desc"}],
        "price_asc": [{"price_min": {"order": "asc", "missing": "_last"}}],
        "price_desc": [{"price_min": {"order": "desc", "missing": "_last"}}],
        "rating": [{"rating": "desc"}, "_score"],
        "popularity": [{"popularity": "desc"}, "_score"],
        "fastest_shipping": [{"fastest_shipping_hours": {"order": "asc", "missing": "_last"}}],
    }
    body = {
        "query": query_body,
        "from": offset,
        "size": limit,
        "track_total_hits": True,
        "sort": sort_map.get(sort, ["_score", {"quality_score": "desc"}]),
        "aggs": {
            "brand": {"terms": {"field": "brand_slug", "size": 100}},
            "category": {"terms": {"field": "category_slug", "size": 100}},
            "lifecycle": {"terms": {"field": "lifecycle", "size": 20}},
            "country": {"terms": {"field": "country", "size": 100}},
            "attribute_facets": {
                "nested": {"path": "attribute_pairs"},
                "aggs": {
                    "codes": {
                        "terms": {"field": "attribute_pairs.code", "size": 100},
                        "aggs": {
                            "values": {"terms": {"field": "attribute_pairs.value", "size": 100}}
                        },
                    }
                },
            },
            "cap_price": {"filter": {"exists": {"field": "price_min"}}},
            "cap_inventory": {"filter": {"exists": {"field": "in_stock"}}},
            "cap_seller": {"filter": {"exists": {"field": "seller_ids"}}},
            "cap_rating": {"filter": {"exists": {"field": "rating"}}},
        },
    }
    response = _client().search(index=settings.SEARCH_INDEX_ALIAS, body=body)
    hits = response["hits"]
    results = []
    for hit in hits["hits"]:
        document = dict(hit["_source"]["document"])
        document["search_score"] = hit.get("_score")
        document["sponsored"] = bool(hit["_source"].get("sponsored", False))
        results.append(document)
    facets = {
        key: [
            {"value": bucket["key"], "count": bucket["doc_count"]}
            for bucket in response.get("aggregations", {}).get(key, {}).get("buckets", [])
        ]
        for key in ("brand", "category", "lifecycle", "country")
    }
    attribute_buckets = (
        response.get("aggregations", {})
        .get("attribute_facets", {})
        .get("codes", {})
        .get("buckets", [])
    )
    facets["attributes"] = [
        {
            "code": bucket["key"],
            "values": [
                {"value": value["key"], "count": value["doc_count"]}
                for value in bucket.get("values", {}).get("buckets", [])
            ],
        }
        for bucket in attribute_buckets
    ]
    aggregations = response.get("aggregations", {})
    return SearchResponse(
        query=query,
        normalized_query=normalize_query(query),
        corrected_query=corrected_query(query, locale),
        count=int(hits["total"]["value"]),
        results=results,
        facets=facets,
        backend="opensearch",
        degraded=False,
        took_ms=round((time.perf_counter() - start) * 1000),
        capabilities={
            "price": int(aggregations.get("cap_price", {}).get("doc_count", 0)) > 0,
            "inventory": int(aggregations.get("cap_inventory", {}).get("doc_count", 0)) > 0,
            "seller": int(aggregations.get("cap_seller", {}).get("doc_count", 0)) > 0,
            "rating": int(aggregations.get("cap_rating", {}).get("doc_count", 0)) > 0,
            "catalog_facets": True,
        },
    )


def search_products(
    *,
    query: str,
    locale: str = "fa-IR",
    filters: dict[str, Any] | None = None,
    sort: str = "relevance",
    limit: int = 24,
    offset: int = 0,
) -> SearchResponse:
    clean_query = query.strip()[:300]
    clean_filters = filters or {}
    if settings.OPENSEARCH_URL:
        try:
            return _opensearch_search(
                clean_query, locale, clean_filters, sort, min(limit, 100), max(offset, 0)
            )
        except Exception as error:  # OpenSearch outage must degrade safely.
            logger.warning(
                "OpenSearch unavailable; using catalog fallback: %s", type(error).__name__
            )
    return _database_search(
        clean_query, locale, clean_filters, sort, min(limit, 100), max(offset, 0)
    )


def autocomplete(query: str, locale: str = "fa-IR", limit: int = 10) -> list[dict[str, Any]]:
    normalized = normalize_query(query)
    if len(normalized) < 2:
        return []
    results: list[dict[str, Any]] = []
    product_matches = search_products(query=query, locale=locale, limit=limit)
    for document in product_matches.results:
        media = document.get("media", [])
        results.append(
            {
                "type": "product",
                "id": str(document["id"]),
                "text": _localized_text(document.get("name", ""), locale),
                "subtitle": str(
                    document.get("brand", {}).get("name_fa")
                    or document.get("brand", {}).get("name", "")
                ),
                "url": f"/products/{document['slug']}",
                "image": str(media[0].get("url", "")) if media else "",
                "sponsored": bool(document.get("sponsored", False)),
            }
        )
    products = Product.objects.filter(published_revision__isnull=False).filter(
        Q(canonical_name__icontains=query)
        | Q(brand__canonical_name__icontains=query)
        | Q(brand__name_fa__icontains=query)
    )[:limit]
    for product in products.select_related("brand"):
        revision = product.published_revision
        if revision is None:
            continue
        revision_name = revision.data.get("name", product.canonical_name)
        display_name = (
            revision_name.get("fa", product.canonical_name)
            if isinstance(revision_name, dict)
            else str(revision_name)
        )
        results.append(
            {
                "type": "product",
                "id": str(product.id),
                "text": display_name,
                "subtitle": product.brand.name_fa or product.brand.canonical_name,
                "url": f"/products/{product.slug}",
                "image": _product_image(product.id),
                "sponsored": False,
            }
        )
    aliases = CatalogName.objects.filter(
        normalized_value__icontains=normalized, status__in=("approved", "published")
    )[:limit]
    product_alias_ids = [item.entity_id for item in aliases if item.entity_type == "product"]
    for product in Product.objects.filter(
        id__in=product_alias_ids, published_revision__isnull=False
    ):
        if any(item["id"] == str(product.id) for item in results):
            continue
        results.append(
            {
                "type": "product",
                "id": str(product.id),
                "text": product.canonical_name,
                "subtitle": "نام جایگزین",
                "url": f"/products/{product.slug}",
                "image": _product_image(product.id),
                "sponsored": False,
            }
        )
    for brand in Brand.objects.filter(published_revision__isnull=False).filter(
        Q(canonical_name__icontains=query) | Q(name_fa__icontains=query)
    )[:limit]:
        results.append(
            {
                "type": "brand",
                "id": str(brand.id),
                "text": brand.name_fa or brand.canonical_name,
                "subtitle": "برند",
                "url": f"/brands/{brand.slug}",
                "image": "",
                "sponsored": False,
            }
        )
    category_terms = synonym_expansions(query, locale)
    category_matches = [
        category
        for category in Category.objects.filter(active=True)
        if any(
            term in normalize_query(f"{category.name_fa} {category.name_en} {category.slug}")
            for term in category_terms
        )
    ]
    category_matches.sort(
        key=lambda category: (
            normalize_query(category.name_fa) not in category_terms,
            not any(normalize_query(category.name_fa).startswith(term) for term in category_terms),
            category.depth,
            category.name_fa,
        )
    )
    category_matches = category_matches[:limit]
    for category in category_matches:
        results.append(
            {
                "type": "category",
                "id": str(category.id),
                "text": category.name_fa,
                "subtitle": category.name_en,
                "url": f"/categories/{category.slug}",
                "image": "",
                "sponsored": False,
            }
        )
    for suggestion in QuerySuggestion.objects.filter(
        locale=locale, active=True, normalized_text__icontains=normalized
    )[:limit]:
        results.append(
            {
                "type": "query",
                "id": str(suggestion.id),
                "text": suggestion.text,
                "subtitle": "پیشنهاد جست‌وجو",
                "url": suggestion.destination or f"/search?q={suggestion.text}",
                "image": "",
                "sponsored": suggestion.sponsored,
            }
        )
    unique: dict[tuple[str, str], dict[str, Any]] = {}
    for item in results:
        unique.setdefault((item["type"], item["id"]), item)

    def suggestion_score(item: dict[str, Any]) -> int:
        text = normalize_query(str(item["text"]))
        subtitle = normalize_query(str(item["subtitle"]))
        type_weight = {"product": 20, "brand": 15, "category": 10, "query": 5}.get(
            str(item["type"]), 0
        )
        if text == normalized:
            return 100 + type_weight
        if text.startswith(normalized):
            return 80 + type_weight
        if normalized in text:
            return 60 + type_weight
        if subtitle == normalized:
            return 55 + type_weight
        return type_weight

    ordered = sorted(unique.values(), key=suggestion_score, reverse=True)
    return ordered[: min(limit, 20)]


def _product_image(product_id: Any) -> str:
    projection = CatalogProjection.objects.filter(
        entity_type="product", entity_id=product_id, target="public", status="ready"
    ).first()
    if not projection:
        return ""
    media = projection.document.get("media", [])
    return str(media[0].get("url", "")) if media else ""


def barcode_lookup(code: str) -> list[dict[str, Any]]:
    normalized = normalize_query(code).replace(" ", "")
    if len(normalized) < 3 or len(normalized) > 120:
        return []
    skus = SKU.objects.select_related("product", "product__brand").filter(
        Q(gtin=normalized) | Q(mpn__iexact=code.strip()) | Q(code__iexact=code.strip()),
        product__published_revision__isnull=False,
    )
    return [
        {
            "confidence": 1.0,
            "match_reason": "exact_identifier",
            "sku_id": str(sku.id),
            "sku": sku.name,
            "product_id": str(sku.product_id),
            "product": sku.product.canonical_name,
            "product_slug": sku.product.slug,
            "brand": sku.product.brand.name_fa or sku.product.brand.canonical_name,
        }
        for sku in skus[:10]
    ]


def identify_candidate(*, barcode: str = "", ocr_text: str = "") -> dict[str, Any]:
    if barcode:
        matches = barcode_lookup(barcode)
        if matches:
            return {"method": "barcode", "persisted_input": False, "matches": matches}
    response = search_products(query=ocr_text, limit=5) if ocr_text.strip() else None
    return {
        "method": "ocr_text",
        "persisted_input": False,
        "notice": "تصویر ذخیره نمی‌شود؛ نتیجه candidate است و باید با بسته‌بندی تطبیق داده شود.",
        "matches": [
            {
                "confidence": min(float(item.get("search_score", 0)) / 100, 0.99),
                "match_reason": "normalized_ocr_text",
                "product_id": item["id"],
                "product": item["name"],
                "product_slug": item["slug"],
                "brand": item.get("brand", {}).get("name_fa") or item.get("brand", {}).get("name"),
            }
            for item in (response.results if response else [])
        ],
    }


def visual_identify_candidate(uploaded: Any) -> dict[str, Any]:
    """Return color-similarity candidates without persisting the uploaded image."""
    size = int(getattr(uploaded, "size", 0))
    if size <= 0 or size > settings.VISUAL_SEARCH_MAX_BYTES:
        raise ValueError("Image must be non-empty and at most 5 MB")
    raw = uploaded.read(settings.VISUAL_SEARCH_MAX_BYTES + 1)
    if len(raw) > settings.VISUAL_SEARCH_MAX_BYTES:
        raise ValueError("Image exceeds the 5 MB limit")
    try:
        with Image.open(io.BytesIO(raw)) as source:
            if source.format not in {"JPEG", "PNG", "WEBP"}:
                raise ValueError("Only JPEG, PNG and WebP images are accepted")
            width, height = source.size
            if width <= 0 or height <= 0 or width * height > settings.VISUAL_SEARCH_MAX_PIXELS:
                raise ValueError("Image dimensions are outside the allowed range")
            image = source.convert("RGB")
            image.thumbnail((64, 64), Image.Resampling.BILINEAR)
            mean = ImageStat.Stat(image).mean[:3]
    except (Image.DecompressionBombError, UnidentifiedImageError, OSError) as error:
        raise ValueError("Image is invalid or unsafe to decode") from error

    published_ids = Product.objects.filter(published_revision__isnull=False).values_list(
        "id", flat=True
    )
    media = MediaAsset.objects.filter(
        entity_type=CatalogRevision.EntityType.PRODUCT,
        entity_id__in=published_ids,
        status=MediaAsset.Status.APPROVED,
    ).exclude(dominant_color="")
    ranked: list[tuple[float, MediaAsset]] = []
    for asset in media:
        color = asset.dominant_color.lstrip("#")
        if len(color) not in (6, 8):
            continue
        try:
            target = tuple(int(color[index : index + 2], 16) for index in (0, 2, 4))
        except ValueError:
            continue
        distance = math.sqrt(sum((mean[index] - target[index]) ** 2 for index in range(3)))
        confidence = max(0.0, 1.0 - distance / math.sqrt(3 * 255**2))
        ranked.append((confidence, asset))
    ranked.sort(key=lambda item: item[0], reverse=True)
    products = Product.objects.select_related("brand").in_bulk(
        [asset.entity_id for _, asset in ranked[:20]]
    )
    matches = []
    seen: set[Any] = set()
    for confidence, asset in ranked:
        if asset.entity_id in seen or asset.entity_id not in products:
            continue
        product = products[asset.entity_id]
        seen.add(asset.entity_id)
        matches.append(
            {
                "confidence": round(confidence, 4),
                "match_reason": "dominant_color_similarity",
                "product_id": str(product.id),
                "product": product.canonical_name,
                "product_slug": product.slug,
                "brand": product.brand.name_fa or product.brand.canonical_name,
            }
        )
        if len(matches) == 5:
            break
    return {
        "method": "visual_color_candidate",
        "persisted_input": False,
        "notice": (
            "تصویر ذخیره نشد؛ تطابق رنگ فقط candidate است و هویت یا اصالت محصول را اثبات نمی‌کند."
        ),
        "matches": matches,
    }


def reindex_catalog(actor: Any | None = None) -> SearchIndexRun:
    timestamp = timezone.now().strftime("%Y%m%d%H%M%S%f")
    index_name = f"{settings.SEARCH_INDEX_ALIAS}-v1-{timestamp}"
    projections = list(
        CatalogProjection.objects.filter(
            target=CatalogProjection.Target.SEARCH,
            entity_type=CatalogRevision.EntityType.PRODUCT,
            status="ready",
        ).order_by("entity_id")
    )
    documents = [projection_to_index_document(item) for item in projections]
    canonical = json.dumps(documents, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    checksum = hashlib.sha256(canonical.encode()).hexdigest()
    run = SearchIndexRun.objects.create(
        alias=settings.SEARCH_INDEX_ALIAS,
        index_name=index_name,
        backend="opensearch" if settings.OPENSEARCH_URL else "database_fallback",
        source_count=len(projections),
        initiated_by=actor,
    )
    if not settings.OPENSEARCH_URL:
        run.status = SearchIndexRun.Status.READY
        run.document_count = len(documents)
        run.checksum_sha256 = checksum
        run.completed_at = timezone.now()
        run.save(update_fields=("status", "document_count", "checksum_sha256", "completed_at"))
        return run
    client = _client()
    try:
        client.indices.create(index=index_name, body=index_mapping())
        if documents:
            helpers.bulk(
                client,
                (
                    {"_index": index_name, "_id": document["id"], "_source": document}
                    for document in documents
                ),
                raise_on_error=True,
            )
        client.indices.refresh(index=index_name)
        count = int(client.count(index=index_name)["count"])
        if count != len(documents):
            raise RuntimeError(f"Index parity mismatch: expected {len(documents)}, got {count}")
        aliases = client.indices.get_alias(name=settings.SEARCH_INDEX_ALIAS, ignore=[404])
        if not isinstance(aliases, dict) or aliases.get("status") == 404:
            aliases = {}
        actions = [
            {"remove": {"index": old, "alias": settings.SEARCH_INDEX_ALIAS}}
            for old, metadata in aliases.items()
            if isinstance(metadata, dict) and "aliases" in metadata
        ]
        actions.append({"add": {"index": index_name, "alias": settings.SEARCH_INDEX_ALIAS}})
        client.indices.update_aliases(body={"actions": actions})
        SearchIndexRun.objects.filter(
            alias=settings.SEARCH_INDEX_ALIAS, status=SearchIndexRun.Status.READY
        ).exclude(pk=run.pk).update(status=SearchIndexRun.Status.SUPERSEDED)
        run.status = SearchIndexRun.Status.READY
        run.document_count = count
        run.checksum_sha256 = checksum
        run.completed_at = timezone.now()
        run.save(update_fields=("status", "document_count", "checksum_sha256", "completed_at"))
    except Exception as error:
        run.status = SearchIndexRun.Status.FAILED
        run.error = str(error)[:500]
        run.completed_at = timezone.now()
        run.save(update_fields=("status", "error", "completed_at"))
        try:
            client.indices.delete(index=index_name, ignore=[404])
        except Exception:
            logger.exception("Failed to remove incomplete search index %s", index_name)
        raise
    return run
