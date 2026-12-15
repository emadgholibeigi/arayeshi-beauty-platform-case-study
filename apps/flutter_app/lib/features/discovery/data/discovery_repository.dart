import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/discovery/domain/discovery_models.dart';

abstract interface class DiscoveryRepository {
  Future<ProductSearchPage> search({
    required String query,
    String? category,
    String? brand,
    String sort = 'relevance',
    Map<String, String> attributes = const {},
    String? ingredientInclude,
    String? ingredientExclude,
  });
  Future<List<SearchSuggestion>> autocomplete(String query);
  Future<IdentificationResult> identify({String? barcode, String? ocrText});
  Future<IdentificationResult> visualIdentify({
    required List<int> bytes,
    required String filename,
    required String contentType,
  });
  Future<ProductComparison> compare(List<String> slugs);
  Future<List<EditorialContent>> content({String? kind});
  Future<EditorialContent> contentDetail(String slug);
}

final class HttpDiscoveryRepository implements DiscoveryRepository {
  HttpDiscoveryRepository(String baseUrl) : _api = AuthApi(baseUrl);

  final AuthApi _api;

  @override
  Future<ProductSearchPage> search({
    required String query,
    String? category,
    String? brand,
    String sort = 'relevance',
    Map<String, String> attributes = const {},
    String? ingredientInclude,
    String? ingredientExclude,
  }) async {
    final parameters = <String, String>{
      'q': query,
      'locale': 'fa-IR',
      'sort': sort,
      if (category?.isNotEmpty == true) 'category': category!,
      if (brand?.isNotEmpty == true) 'brand': brand!,
      if (ingredientInclude?.isNotEmpty == true)
        'ingredient_include': ingredientInclude!,
      if (ingredientExclude?.isNotEmpty == true)
        'ingredient_exclude': ingredientExclude!,
      for (final item in attributes.entries) 'attr.${item.key}': item.value,
    };
    final payload =
        await _api.get(
              '/discovery/search/?${Uri(queryParameters: parameters).query}',
            )
            as Map<String, dynamic>;
    return ProductSearchPage.fromJson(payload);
  }

  @override
  Future<List<SearchSuggestion>> autocomplete(String query) async {
    if (query.trim().isEmpty) return const [];
    final suffix = Uri(
      queryParameters: {'q': query.trim(), 'locale': 'fa-IR'},
    ).query;
    final payload =
        await _api.get('/discovery/autocomplete/?$suffix') as List<dynamic>;
    return payload
        .whereType<Map<String, dynamic>>()
        .map(SearchSuggestion.fromJson)
        .toList();
  }

  @override
  Future<IdentificationResult> identify({
    String? barcode,
    String? ocrText,
  }) async {
    final payload = await _api.post('/discovery/identify/', {
      if (barcode?.trim().isNotEmpty == true) 'barcode': barcode!.trim(),
      if (ocrText?.trim().isNotEmpty == true) 'ocr_text': ocrText!.trim(),
    });
    return IdentificationResult.fromJson(payload);
  }

  @override
  Future<IdentificationResult> visualIdentify({
    required List<int> bytes,
    required String filename,
    required String contentType,
  }) async {
    final payload = await _api.postFile(
      '/discovery/identify/image/',
      bytes: bytes,
      filename: filename,
      contentType: contentType,
    );
    return IdentificationResult.fromJson(payload);
  }

  @override
  Future<ProductComparison> compare(List<String> slugs) async {
    final payload = await _api.post('/discovery/compare/', {'products': slugs});
    return ProductComparison.fromJson(payload);
  }

  @override
  Future<List<EditorialContent>> content({String? kind}) async {
    final parameters = <String, String>{
      'locale': 'fa-IR',
      if (kind?.isNotEmpty == true) 'kind': kind!,
    };
    final payload =
        await _api.get('/content/?${Uri(queryParameters: parameters).query}')
            as List<dynamic>;
    return payload
        .whereType<Map<String, dynamic>>()
        .map(EditorialContent.fromJson)
        .toList();
  }

  @override
  Future<EditorialContent> contentDetail(String slug) async {
    final payload =
        await _api.get('/content/${Uri.encodeComponent(slug)}/?locale=fa-IR')
            as Map<String, dynamic>;
    return EditorialContent.fromJson(payload);
  }
}
