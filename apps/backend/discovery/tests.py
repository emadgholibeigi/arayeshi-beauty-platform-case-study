from __future__ import annotations

import io
from types import SimpleNamespace
from unittest.mock import patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.utils import timezone
from PIL import Image
from rest_framework.test import APIClient

from catalog.models import CatalogProjection, Product
from core.models import AuditEvent
from iam.models import Role, RoleAssignment, User

from .models import (
    ComparisonSet,
    ContentEntry,
    ContentRevision,
    FollowSubscription,
    RecentView,
    SavedSearch,
    SearchEvent,
    SearchGap,
    SearchIndexRun,
    SynonymRule,
    Wishlist,
)
from .normalization import normalize_query, redact_query, safe_filters
from .search import (
    autocomplete,
    barcode_lookup,
    identify_candidate,
    index_mapping,
    projection_to_index_document,
    reindex_catalog,
    search_products,
)
from .services import (
    DiscoveryWorkflowError,
    comparison_payload,
    create_content_revision,
    publish_content,
    record_search_event,
    review_content,
    save_comparison,
    submit_content,
)


class PhaseThreeTests(TestCase):
    @classmethod
    def setUpTestData(cls) -> None:
        call_command("seed_phase_one", verbosity=0)
        call_command("seed_phase_two", with_demo=True, verbosity=0)
        call_command("seed_phase_three", with_demo=True, verbosity=0)

    def setUp(self) -> None:
        self.client = APIClient()
        self.customer = User.objects.create_user(
            email=f"customer-{self._testMethodName}@example.invalid"
        )

    def test_persian_normalization_handles_arabic_letters_diacritics_zwnj_and_digits(self) -> None:
        self.assertEqual(normalize_query("  كِرِم‌پودر ۱۲۳  "), "کرم پودر 123")

    def test_privacy_redaction_removes_contact_and_long_identifiers(self) -> None:
        redacted, changed = redact_query(
            "محصول برای test@example.com و 09123456789 کد 6037991234567890"
        )
        self.assertTrue(changed)
        self.assertNotIn("test@example.com", redacted)
        self.assertNotIn("09123456789", redacted)
        self.assertIn("[email]", redacted)
        self.assertIn("[phone]", redacted)
        self.assertIn("[number]", redacted)

    def test_safe_filters_drop_unknown_and_limit_nested_input(self) -> None:
        result = safe_filters(
            {
                "brand": "lumera-lab-demo",
                "secret": "must-drop",
                "attributes": {"finish": "matte"},
            }
        )
        self.assertEqual(result["brand"], "lumera-lab-demo")
        self.assertNotIn("secret", result)
        self.assertEqual(result["attributes"], {"finish": "matte"})

    def test_typo_transliteration_and_mixed_language_search(self) -> None:
        typo = search_products(query="رژلب")
        latin = search_products(query="Lumera")
        mixed = search_products(query="رژ لب Velvet")
        self.assertGreaterEqual(typo.count, 2)
        self.assertEqual(typo.corrected_query, "رژ لب")
        self.assertGreaterEqual(latin.count, 2)
        self.assertIsNone(latin.corrected_query)
        self.assertEqual(mixed.results[0]["slug"], "lumera-velvet-proof-demo")

    def test_search_facets_sort_contract_and_commerce_capabilities_are_honest(self) -> None:
        result = search_products(
            query="رژ لب",
            filters={"category": "lipstick", "attributes": {"finish": "matte"}},
            sort="relevance",
        )
        self.assertEqual(result.count, 1)
        self.assertEqual(result.results[0]["sponsored"], False)
        self.assertTrue(result.facets["category"])
        self.assertTrue(result.capabilities["catalog_facets"])
        self.assertFalse(result.capabilities["price"])
        self.assertFalse(result.capabilities["inventory"])

    @override_settings(OPENSEARCH_URL="http://opensearch.test:9200")
    def test_opensearch_query_keeps_dynamic_filters_facets_and_honest_capabilities(self) -> None:
        projection = CatalogProjection.objects.get(
            target="search", entity_id=Product.objects.get(slug="lumera-velvet-proof-demo").id
        )
        indexed = projection_to_index_document(projection)
        self.assertTrue(indexed["attribute_pairs"])
        self.assertIsNone(indexed["rating"])
        captured: dict[str, object] = {}

        def fake_search(**kwargs: object) -> dict[str, object]:
            captured.update(kwargs)
            return {
                "hits": {
                    "total": {"value": 1},
                    "hits": [
                        {
                            "_score": 9.0,
                            "_source": {"document": projection.document, "sponsored": False},
                        }
                    ],
                },
                "aggregations": {
                    "brand": {"buckets": [{"key": "lumera-lab-demo", "doc_count": 1}]},
                    "category": {"buckets": [{"key": "lipstick", "doc_count": 1}]},
                    "lifecycle": {"buckets": []},
                    "country": {"buckets": []},
                    "attribute_facets": {
                        "codes": {
                            "buckets": [
                                {
                                    "key": "finish",
                                    "values": {"buckets": [{"key": "matte", "doc_count": 1}]},
                                }
                            ]
                        }
                    },
                    "cap_price": {"doc_count": 0},
                    "cap_inventory": {"doc_count": 0},
                    "cap_seller": {"doc_count": 0},
                    "cap_rating": {"doc_count": 0},
                },
            }

        with patch(
            "discovery.search._client",
            return_value=SimpleNamespace(search=fake_search),
        ):
            result = search_products(
                query="DEMO-LVD-35",
                filters={
                    "attributes": {"finish": "matte"},
                    "ingredient_include": ["GLYCERIN"],
                    "ingredient_exclude": ["PARFUM"],
                },
            )
        self.assertEqual(result.backend, "opensearch")
        self.assertFalse(result.capabilities["price"])
        self.assertEqual(result.facets["attributes"][0]["code"], "finish")
        body = captured["body"]
        assert isinstance(body, dict)
        bool_query = body["query"]["bool"]
        self.assertTrue(bool_query["filter"])
        self.assertTrue(bool_query["must_not"])

    def test_autocomplete_contains_typed_product_brand_category_and_query_results(self) -> None:
        product = autocomplete("Velvet")
        brand = autocomplete("Lumera")
        category = autocomplete("مراقبت پوست")
        query = autocomplete("رژ لب مات")
        self.assertIn("product", {item["type"] for item in product})
        self.assertIn("brand", {item["type"] for item in brand})
        self.assertIn("category", {item["type"] for item in category})
        self.assertIn("query", {item["type"] for item in query})
        self.assertTrue(all(not item["text"].startswith("{") for item in brand))

    def test_multilingual_revision_name_is_scalar_in_public_and_search_projection(self) -> None:
        product = Product.objects.get(slug="lumera-satin-proof-demo")
        documents = CatalogProjection.objects.filter(entity_id=product.id).values_list(
            "document", flat=True
        )
        self.assertTrue(documents)
        self.assertTrue(all(item["name"] == "رژ لب Satin Proof (نمایشی)" for item in documents))

    def test_barcode_and_ocr_identification_are_candidate_only_and_ephemeral(self) -> None:
        self.assertEqual(barcode_lookup("DEMO-LVD-35")[0]["match_reason"], "exact_identifier")
        result = identify_candidate(ocr_text="Lumera Velvet Proof Rose 35")
        self.assertEqual(result["method"], "ocr_text")
        self.assertFalse(result["persisted_input"])
        self.assertEqual(result["matches"][0]["product_slug"], "lumera-velvet-proof-demo")
        self.assertEqual(SearchEvent.objects.count(), 0)

    def test_visual_identification_decodes_safely_and_never_persists_image(self) -> None:
        buffer = io.BytesIO()
        Image.new("RGB", (32, 32), "#742C4F").save(buffer, format="PNG")
        upload = SimpleUploadedFile(
            "synthetic-packshot.png", buffer.getvalue(), content_type="image/png"
        )
        response = self.client.post(
            "/api/v1/discovery/identify/image/", {"image": upload}, format="multipart"
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.data["persisted_input"])
        self.assertEqual(response.data["method"], "visual_color_candidate")
        self.assertEqual(response.data["matches"][0]["product_slug"], "lumera-velvet-proof-demo")
        self.assertEqual(SearchEvent.objects.count(), 0)

    def test_visual_identification_rejects_disguised_non_image(self) -> None:
        upload = SimpleUploadedFile("fake.png", b"not an image", content_type="image/png")
        response = self.client.post(
            "/api/v1/discovery/identify/image/", {"image": upload}, format="multipart"
        )
        self.assertEqual(response.status_code, 400)

    def test_comparison_requires_two_to_four_published_products_in_same_leaf_category(self) -> None:
        result = comparison_payload(["lumera-velvet-proof-demo", "lumera-satin-proof-demo"])
        self.assertEqual(len(result["products"]), 2)
        self.assertTrue(any(row["different"] for row in result["rows"]))
        with self.assertRaisesMessage(DiscoveryWorkflowError, "2 to 4"):
            comparison_payload(["lumera-velvet-proof-demo"])

    def test_search_event_without_consent_is_not_stored(self) -> None:
        event = record_search_event(
            event_type="search",
            consent=False,
            consent_version="",
            session_id="anonymous-session",
            query="رژ لب",
            filters={},
            result_count=2,
        )
        self.assertIsNone(event)
        self.assertFalse(SearchEvent.objects.exists())

    def test_consented_sensitive_zero_result_is_redacted_but_not_added_to_gap(self) -> None:
        event = record_search_event(
            event_type="zero_result",
            consent=True,
            consent_version="analytics-v1",
            session_id="anonymous-session",
            query="test@example.com 09123456789",
            filters={},
            result_count=0,
        )
        self.assertIsNotNone(event)
        assert event is not None
        self.assertNotIn("test@example.com", event.query_redacted)
        self.assertFalse(SearchGap.objects.exists())

    def test_zero_result_gap_is_aggregated_with_owner_sla(self) -> None:
        for _ in range(2):
            record_search_event(
                event_type="zero_result",
                consent=True,
                consent_version="analytics-v1",
                session_id="anonymous-session",
                query="برند پیدا نشدنی نمونه",
                filters={},
                result_count=0,
            )
        gap = SearchGap.objects.get()
        self.assertEqual(gap.occurrences, 2)
        self.assertGreater(gap.due_at, timezone.now())
        self.assertEqual(gap.status, SearchGap.Status.OPEN)

    def test_search_event_is_immutable(self) -> None:
        event = record_search_event(
            event_type="search",
            consent=True,
            consent_version="analytics-v1",
            session_id="session",
            query="لومرا",
            filters={},
            result_count=2,
        )
        assert event is not None
        event.result_count = 99
        with self.assertRaisesMessage(ValueError, "immutable"):
            event.save()

    def test_wishlist_is_owner_scoped_and_shared_only_after_opt_in(self) -> None:
        self.client.force_authenticate(user=self.customer)
        created = self.client.post(
            "/api/v1/me/wishlists/",
            {"name": "روتین من", "visibility": "private"},
            format="json",
        )
        self.assertEqual(created.status_code, 201)
        wishlist_id = created.data["id"]
        product = Product.objects.get(slug="lumera-velvet-proof-demo")
        added = self.client.post(
            f"/api/v1/me/wishlists/{wishlist_id}/items/",
            {"product": str(product.id), "note": "بررسی بعدی"},
            format="json",
        )
        self.assertEqual(added.status_code, 201)
        token = created.data["share_token"]
        self.client.force_authenticate(user=None)
        self.assertEqual(self.client.get(f"/api/v1/wishlists/shared/{token}/").status_code, 404)
        wishlist = Wishlist.objects.get(pk=wishlist_id)
        wishlist.visibility = Wishlist.Visibility.UNLISTED
        wishlist.save()
        self.assertEqual(self.client.get(f"/api/v1/wishlists/shared/{token}/").status_code, 200)

    def test_saved_search_requires_explicit_alert_opt_in(self) -> None:
        self.client.force_authenticate(user=self.customer)
        response = self.client.post(
            "/api/v1/me/saved-searches/",
            {
                "name": "مات‌های من",
                "query": "رژلب مات",
                "filters": {"category": "lipstick", "unknown": "drop"},
                "alert_opt_in": False,
                "frequency": "weekly",
                "cooldown_hours": 24,
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        item = SavedSearch.objects.get()
        self.assertFalse(item.alert_opt_in)
        self.assertEqual(item.normalized_query, "رژلب مات")
        self.assertNotIn("unknown", item.filters)

    def test_follow_and_recent_views_are_user_scoped(self) -> None:
        self.client.force_authenticate(user=self.customer)
        product = Product.objects.get(slug="lumera-velvet-proof-demo")
        follow = self.client.post(
            "/api/v1/me/follows/",
            {
                "target_type": "product",
                "target_id": str(product.id),
                "channel": "in_app",
                "frequency": "weekly",
                "active": True,
            },
            format="json",
        )
        self.assertEqual(follow.status_code, 201)
        for _ in range(2):
            self.assertEqual(
                self.client.post(
                    "/api/v1/me/recent-views/", {"product": str(product.id)}, format="json"
                ).status_code,
                201,
            )
        self.assertEqual(FollowSubscription.objects.get().user, self.customer)
        self.assertEqual(RecentView.objects.get().view_count, 2)

    def test_saved_comparison_can_be_shared_only_when_public(self) -> None:
        comparison = save_comparison(
            user=self.customer,
            name="دو فینیش",
            slugs=["lumera-velvet-proof-demo", "lumera-satin-proof-demo"],
            public=True,
        )
        self.assertEqual(ComparisonSet.objects.count(), 1)
        response = self.client.get(f"/api/v1/comparisons/shared/{comparison.share_token}/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["products"]), 2)

    def test_content_workflow_requires_independent_author_reviewer_publisher(self) -> None:
        author = User.objects.get(email="phase3-author@example.invalid")
        reviewer = User.objects.get(email="phase3-reviewer@example.invalid")
        publisher = User.objects.get(email="phase3-publisher@example.invalid")
        entry = ContentEntry.objects.create(
            slug="workflow-test",
            kind="guide",
            locale="fa-IR",
            owner=author,
        )
        revision = create_content_revision(
            entry=entry,
            actor=author,
            data={
                "title": "راهنمای آزمون",
                "excerpt": "خلاصه آزمون",
                "body": [{"type": "paragraph", "text": "متن آزمون"}],
                "seo_title": "عنوان سئو آزمون",
                "seo_description": "توضیح سئو آزمون کنترل گردش کار",
                "canonical_path": "/magazine/workflow-test",
                "source_label": "Test source",
            },
            change_summary="workflow acceptance",
        )
        submit_content(revision, author)
        with self.assertRaisesMessage(DiscoveryWorkflowError, "author cannot review"):
            review_content(revision, author, True, "self")
        review_content(revision, reviewer, True, "peer")
        with self.assertRaisesMessage(DiscoveryWorkflowError, "independent"):
            publish_content(revision, reviewer)
        published = publish_content(revision, publisher)
        self.assertEqual(published.state, ContentRevision.State.PUBLISHED)

    def test_public_content_exposes_only_published_revision_and_seo_metadata(self) -> None:
        response = self.client.get("/api/v1/content/inci-basics/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["schema_type"], "Article")
        self.assertEqual(response.data["revision"], 1)
        self.assertTrue(response.data["seo_title"])

    @override_settings(OPENSEARCH_URL="http://unavailable.invalid:9200")
    def test_opensearch_outage_uses_degraded_database_fallback(self) -> None:
        with patch("discovery.search._opensearch_search", side_effect=RuntimeError("outage")):
            result = search_products(query="لومرا")
        self.assertEqual(result.backend, "database_fallback")
        self.assertTrue(result.degraded)
        self.assertGreaterEqual(result.count, 2)

    def test_index_mapping_has_persian_zwnj_autocomplete_and_commerce_fields(self) -> None:
        mapping = index_mapping()
        analysis = mapping["settings"]["analysis"]
        properties = mapping["mappings"]["properties"]
        self.assertIn("zwnj_to_space", analysis["char_filter"])
        self.assertIn("fa_autocomplete", analysis["analyzer"])
        self.assertIn("price_min", properties)
        self.assertIn("in_stock", properties)

    def test_database_reindex_has_exact_product_projection_parity_and_checksum(self) -> None:
        run = reindex_catalog()
        source_count = CatalogProjection.objects.filter(
            target="search", entity_type="product", status="ready"
        ).count()
        self.assertEqual(run.status, SearchIndexRun.Status.READY)
        self.assertEqual(run.document_count, source_count)
        self.assertEqual(len(run.checksum_sha256), 64)

    def test_public_search_autocomplete_compare_and_identify_contracts(self) -> None:
        search = self.client.get("/api/v1/discovery/search/?q=رژلب&attr.finish=matte")
        suggest = self.client.get("/api/v1/discovery/autocomplete/?q=Lumera")
        identify = self.client.post(
            "/api/v1/discovery/identify/", {"barcode": "DEMO-LVD-35"}, format="json"
        )
        compare = self.client.post(
            "/api/v1/discovery/compare/",
            {"products": ["lumera-velvet-proof-demo", "lumera-satin-proof-demo"]},
            format="json",
        )
        self.assertEqual(search.status_code, 200)
        self.assertEqual(search.data["count"], 1)
        self.assertEqual(suggest.status_code, 200)
        self.assertEqual(identify.status_code, 200)
        self.assertEqual(compare.status_code, 200)

    def test_console_gap_triage_requires_mfa_role_and_writes_audit(self) -> None:
        record_search_event(
            event_type="zero_result",
            consent=True,
            consent_version="analytics-v1",
            session_id="gap-session",
            query="محصول ناشناخته تست",
            filters={},
            result_count=0,
        )
        gap = SearchGap.objects.get()
        expert = User.objects.create_user(email="phase3-gap-expert@example.invalid")
        RoleAssignment.objects.create(
            user=expert,
            role=Role.objects.get(code="catalog_publisher"),
            scope_type="global",
            scope_id="*",
            reason="Phase 3 test",
        )
        self.client.force_authenticate(
            user=expert, token=SimpleNamespace(mfa_verified_at=timezone.now())
        )
        response = self.client.post(
            f"/api/v1/console/discovery/gaps/{gap.id}/triage/",
            {
                "gap_type": "catalog",
                "status": "triaged",
                "severity": "high",
                "resolution": "به صف کاتالوگ متصل شد",
                "linked_entity_type": "",
                "linked_entity_id": None,
            },
            format="json",
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(AuditEvent.objects.filter(action="discovery.gap.triaged").exists())

    def test_synonym_owner_cannot_activate_own_rule(self) -> None:
        rule = SynonymRule.objects.create(
            locale="fa-IR",
            canonical="نمونه",
            normalized_canonical="نمونه",
            terms=["نمونه غلط"],
            normalized_terms=["نمونه غلط"],
            kind="typo",
            source_label="test",
            owner=self.customer,
        )
        role = Role.objects.get(code="catalog_expert")
        RoleAssignment.objects.create(
            user=self.customer,
            role=role,
            scope_type="global",
            scope_id="*",
            reason="Phase 3 test",
        )
        self.client.force_authenticate(
            user=self.customer, token=SimpleNamespace(mfa_verified_at=timezone.now())
        )
        response = self.client.post(f"/api/v1/console/discovery/synonyms/{rule.id}/activate/")
        self.assertEqual(response.status_code, 400)

    def test_seed_and_evaluation_commands_are_idempotent(self) -> None:
        call_command("seed_phase_three", with_demo=True, check=True, verbosity=0)
        reindex_catalog()
        call_command("evaluate_phase_three", check=True, iterations=5, verbosity=0)
        self.assertEqual(SynonymRule.objects.filter(status="active").count(), 33)
