import 'package:arayeshi/features/discovery/domain/discovery_models.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('parses search capabilities, facets and published products', () {
    final page = ProductSearchPage.fromJson({
      'query': 'رژ لب',
      'corrected_query': 'رژلب',
      'count': 1,
      'backend': 'opensearch',
      'degraded': false,
      'took_ms': 7,
      'capabilities': {
        'price': false,
        'inventory': false,
        'catalog_facets': true,
      },
      'facets': {
        'brand': [
          {'value': 'lumera', 'count': 1},
        ],
      },
      'results': [
        {
          'slug': 'lumera-proof',
          'name': 'Proof Lipstick',
          'brand': {'slug': 'lumera', 'name': 'Lumera', 'name_fa': 'لومرا'},
          'category': {'name': 'رژ لب'},
          'description': {'fa': 'شرح'},
          'usage': {'fa': 'مصرف'},
          'warnings': {'fa': 'هشدار'},
          'formulas': <dynamic>[],
          'sources': <dynamic>[],
          'skus': <dynamic>[],
          'recalls': <dynamic>[],
        },
      ],
    });

    expect(page.count, 1);
    expect(page.correctedQuery, 'رژلب');
    expect(page.products.single.slug, 'lumera-proof');
    expect(page.facets['brand']?.single.value, 'lumera');
    expect(page.capabilities['price'], isFalse);
  });

  test('identification response keeps ephemeral privacy contract', () {
    final result = IdentificationResult.fromJson({
      'method': 'ocr_text',
      'persisted_input': false,
      'notice': 'candidate only',
      'matches': [
        {
          'product_slug': 'lumera-proof',
          'product_name': 'Proof Lipstick',
          'match_reason': 'text_similarity',
          'score': 0.91,
        },
      ],
    });

    expect(result.persistedInput, isFalse);
    expect(result.matches.single.slug, 'lumera-proof');
  });

  test('comparison parser retains differing source-backed rows', () {
    final comparison = ProductComparison.fromJson({
      'products': <dynamic>[],
      'rows': [
        {
          'code': 'finish',
          'values': ['matte', 'satin'],
          'different': true,
        },
      ],
      'source_notice': 'published revisions',
    });

    expect(comparison.rows.single.different, isTrue);
    expect(comparison.rows.single.values, ['matte', 'satin']);
  });
}
