import 'package:arayeshi/features/catalog/domain/catalog_models.dart';

final class SearchSuggestion {
  const SearchSuggestion({
    required this.type,
    required this.id,
    required this.text,
    required this.subtitle,
    required this.url,
    required this.image,
    required this.sponsored,
  });

  factory SearchSuggestion.fromJson(Map<String, dynamic> json) =>
      SearchSuggestion(
        type: json['type']?.toString() ?? '',
        id: json['id']?.toString() ?? '',
        text: json['text']?.toString() ?? '',
        subtitle: json['subtitle']?.toString() ?? '',
        url: json['url']?.toString() ?? '',
        image: json['image']?.toString() ?? '',
        sponsored: json['sponsored'] == true,
      );

  final String type;
  final String id;
  final String text;
  final String subtitle;
  final String url;
  final String image;
  final bool sponsored;
}

final class FacetValue {
  const FacetValue({required this.value, required this.count});

  factory FacetValue.fromJson(Map<String, dynamic> json) => FacetValue(
    value: json['value']?.toString() ?? '',
    count: (json['count'] as num?)?.toInt() ?? 0,
  );

  final String value;
  final int count;
}

final class AttributeFacet {
  const AttributeFacet({required this.code, required this.values});

  factory AttributeFacet.fromJson(Map<String, dynamic> json) => AttributeFacet(
    code: json['code']?.toString() ?? '',
    values: (json['values'] as List<dynamic>? ?? const [])
        .whereType<Map<String, dynamic>>()
        .map(FacetValue.fromJson)
        .toList(),
  );

  final String code;
  final List<FacetValue> values;
}

final class ProductSearchPage {
  const ProductSearchPage({
    required this.query,
    required this.correctedQuery,
    required this.count,
    required this.products,
    required this.facets,
    required this.attributeFacets,
    required this.backend,
    required this.degraded,
    required this.tookMs,
    required this.capabilities,
  });

  factory ProductSearchPage.fromJson(Map<String, dynamic> json) {
    final rawFacets = json['facets'] as Map<String, dynamic>? ?? const {};
    final facets = <String, List<FacetValue>>{};
    for (final key in const ['brand', 'category', 'lifecycle', 'country']) {
      facets[key] = (rawFacets[key] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .map(FacetValue.fromJson)
          .toList();
    }
    return ProductSearchPage(
      query: json['query']?.toString() ?? '',
      correctedQuery: json['corrected_query']?.toString(),
      count: (json['count'] as num?)?.toInt() ?? 0,
      products: (json['results'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .map(CatalogProduct.fromJson)
          .toList(),
      facets: facets,
      attributeFacets: (rawFacets['attributes'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .map(AttributeFacet.fromJson)
          .toList(),
      backend: json['backend']?.toString() ?? '',
      degraded: json['degraded'] == true,
      tookMs: (json['took_ms'] as num?)?.toInt() ?? 0,
      capabilities: (json['capabilities'] as Map<String, dynamic>? ?? const {})
          .map((key, value) => MapEntry(key, value == true)),
    );
  }

  final String query;
  final String? correctedQuery;
  final int count;
  final List<CatalogProduct> products;
  final Map<String, List<FacetValue>> facets;
  final List<AttributeFacet> attributeFacets;
  final String backend;
  final bool degraded;
  final int tookMs;
  final Map<String, bool> capabilities;
}

final class IdentifyMatch {
  const IdentifyMatch({
    required this.slug,
    required this.name,
    required this.brand,
    required this.reason,
    required this.score,
  });

  factory IdentifyMatch.fromJson(Map<String, dynamic> json) => IdentifyMatch(
    slug: json['product_slug']?.toString() ?? json['slug']?.toString() ?? '',
    name: json['product_name']?.toString() ?? json['name']?.toString() ?? '',
    brand: json['brand']?.toString() ?? '',
    reason: json['match_reason']?.toString() ?? '',
    score:
        (json['score'] as num?)?.toDouble() ??
        (json['confidence'] as num?)?.toDouble() ??
        0,
  );

  final String slug;
  final String name;
  final String brand;
  final String reason;
  final double score;
}

final class IdentificationResult {
  const IdentificationResult({
    required this.method,
    required this.persistedInput,
    required this.notice,
    required this.matches,
  });

  factory IdentificationResult.fromJson(Map<String, dynamic> json) =>
      IdentificationResult(
        method: json['method']?.toString() ?? '',
        persistedInput: json['persisted_input'] == true,
        notice: json['notice']?.toString() ?? '',
        matches: (json['matches'] as List<dynamic>? ?? const [])
            .whereType<Map<String, dynamic>>()
            .map(IdentifyMatch.fromJson)
            .toList(),
      );

  final String method;
  final bool persistedInput;
  final String notice;
  final List<IdentifyMatch> matches;
}

final class ComparisonRow {
  const ComparisonRow({
    required this.code,
    required this.values,
    required this.different,
  });

  factory ComparisonRow.fromJson(Map<String, dynamic> json) => ComparisonRow(
    code: json['code']?.toString() ?? '',
    values: List<dynamic>.from(json['values'] as List<dynamic>? ?? const []),
    different: json['different'] == true,
  );

  final String code;
  final List<dynamic> values;
  final bool different;
}

final class ProductComparison {
  const ProductComparison({
    required this.products,
    required this.rows,
    required this.sourceNotice,
  });

  factory ProductComparison.fromJson(Map<String, dynamic> json) =>
      ProductComparison(
        products: (json['products'] as List<dynamic>? ?? const [])
            .whereType<Map<String, dynamic>>()
            .map(CatalogProduct.fromJson)
            .toList(),
        rows: (json['rows'] as List<dynamic>? ?? const [])
            .whereType<Map<String, dynamic>>()
            .map(ComparisonRow.fromJson)
            .toList(),
        sourceNotice: json['source_notice']?.toString() ?? '',
      );

  final List<CatalogProduct> products;
  final List<ComparisonRow> rows;
  final String sourceNotice;
}

final class EditorialContent {
  const EditorialContent({
    required this.slug,
    required this.kind,
    required this.title,
    required this.excerpt,
    required this.body,
    required this.sourceLabel,
    required this.sourceUrl,
    required this.revision,
  });

  factory EditorialContent.fromJson(Map<String, dynamic> json) =>
      EditorialContent(
        slug: json['slug']?.toString() ?? '',
        kind: json['kind']?.toString() ?? '',
        title: json['title']?.toString() ?? '',
        excerpt: json['excerpt']?.toString() ?? '',
        body: (json['body'] as List<dynamic>? ?? const [])
            .whereType<Map<String, dynamic>>()
            .toList(),
        sourceLabel: json['source_label']?.toString() ?? '',
        sourceUrl: json['source_url']?.toString() ?? '',
        revision: (json['revision'] as num?)?.toInt() ?? 0,
      );

  final String slug;
  final String kind;
  final String title;
  final String excerpt;
  final List<Map<String, dynamic>> body;
  final String sourceLabel;
  final String sourceUrl;
  final int revision;
}
