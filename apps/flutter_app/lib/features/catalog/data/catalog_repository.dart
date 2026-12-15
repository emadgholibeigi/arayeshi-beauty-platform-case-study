import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/catalog/domain/catalog_models.dart';

abstract interface class CatalogRepository {
  Future<List<CatalogCategory>> categories();
  Future<List<CatalogProduct>> products({String? category, String? brand});
  Future<CatalogProduct> product(String slug);
  Future<Map<String, dynamic>> brand(String slug);
  Future<Map<String, dynamic>> category(String slug);
}

final class HttpCatalogRepository implements CatalogRepository {
  HttpCatalogRepository(String baseUrl) : _api = AuthApi(baseUrl);

  final AuthApi _api;

  @override
  Future<List<CatalogCategory>> categories() async {
    final payload = await _api.get('/catalog/categories/') as List<dynamic>;
    return payload
        .whereType<Map<String, dynamic>>()
        .map(CatalogCategory.fromJson)
        .toList();
  }

  @override
  Future<List<CatalogProduct>> products({
    String? category,
    String? brand,
  }) async {
    final parameters = <String>[
      if (category != null) 'category=${Uri.encodeQueryComponent(category)}',
      if (brand != null) 'brand=${Uri.encodeQueryComponent(brand)}',
    ];
    final suffix = parameters.isEmpty ? '' : '?${parameters.join('&')}';
    final payload =
        await _api.get('/catalog/products/$suffix') as Map<String, dynamic>;
    return (payload['results'] as List<dynamic>? ?? const [])
        .whereType<Map<String, dynamic>>()
        .map(CatalogProduct.fromJson)
        .toList();
  }

  @override
  Future<CatalogProduct> product(String slug) async {
    final payload =
        await _api.get('/catalog/products/${Uri.encodeComponent(slug)}/')
            as Map<String, dynamic>;
    return CatalogProduct.fromJson(payload);
  }

  @override
  Future<Map<String, dynamic>> brand(String slug) async =>
      await _api.get('/catalog/brands/${Uri.encodeComponent(slug)}/')
          as Map<String, dynamic>;

  @override
  Future<Map<String, dynamic>> category(String slug) async =>
      await _api.get('/catalog/categories/${Uri.encodeComponent(slug)}/')
          as Map<String, dynamic>;
}
