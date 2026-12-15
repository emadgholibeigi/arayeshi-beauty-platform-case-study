import 'package:arayeshi/app/app.dart';
import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:arayeshi/features/auth/domain/token_store.dart';
import 'package:arayeshi/features/catalog/data/catalog_repository.dart';
import 'package:arayeshi/features/catalog/domain/catalog_models.dart';
import 'package:arayeshi/features/discovery/data/discovery_repository.dart';
import 'package:arayeshi/features/discovery/domain/discovery_models.dart';
import 'package:arayeshi/features/system/domain/health_service.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

final class ConnectedHealth implements HealthService {
  @override
  Future<bool> isLive() async => true;
}

final class EmptyStore implements TokenStore {
  @override
  Future<void> clear() async {}
  @override
  Future<String?> readAccessToken() async => null;
  @override
  Future<String?> readRefreshToken() async => null;
  @override
  Future<void> write({
    required String accessToken,
    required String refreshToken,
  }) async {}
}

final class FixtureCatalog implements CatalogRepository {
  final productFixture = const CatalogProduct(
    id: '00000000-0000-0000-0000-000000000001',
    slug: 'fixture-lipstick',
    name: 'رژ لب منبع‌دار',
    brand: CatalogBrand(
      slug: 'fixture-brand',
      name: 'برند نمایشی',
      englishName: 'Fixture Brand',
    ),
    category: 'رژ لب',
    categorySlug: 'lipstick',
    lifecycle: 'active',
    coverage: 'D3',
    revision: 1,
    description: 'شرح رسمی fixture',
    usage: 'روش مصرف fixture',
    warnings: 'هشدار fixture',
    formulaNotice: 'بسته‌بندی را بررسی کنید.',
    formulas: [],
    sources: [],
    skus: [],
    recalls: [],
  );

  @override
  Future<Map<String, dynamic>> brand(String slug) async => {};
  @override
  Future<List<CatalogCategory>> categories() async => const [
    CatalogCategory(
      slug: 'makeup',
      name: 'آرایش',
      englishName: 'Makeup',
      depth: 1,
    ),
  ];
  @override
  Future<Map<String, dynamic>> category(String slug) async => {};
  @override
  Future<CatalogProduct> product(String slug) async => productFixture;
  @override
  Future<List<CatalogProduct>> products({
    String? category,
    String? brand,
  }) async => [productFixture];
}

final class FixtureDiscovery implements DiscoveryRepository {
  FixtureDiscovery(this.product);
  final CatalogProduct product;

  @override
  Future<List<SearchSuggestion>> autocomplete(String query) async => const [];

  @override
  Future<ProductComparison> compare(List<String> slugs) async =>
      const ProductComparison(products: [], rows: [], sourceNotice: '');

  @override
  Future<List<EditorialContent>> content({String? kind}) async => const [];

  @override
  Future<EditorialContent> contentDetail(String slug) =>
      throw UnimplementedError();

  @override
  Future<IdentificationResult> identify({
    String? barcode,
    String? ocrText,
  }) async => const IdentificationResult(
    method: 'barcode',
    persistedInput: false,
    notice: '',
    matches: [],
  );

  @override
  Future<IdentificationResult> visualIdentify({
    required List<int> bytes,
    required String filename,
    required String contentType,
  }) async => const IdentificationResult(
    method: 'visual',
    persistedInput: false,
    notice: '',
    matches: [],
  );

  @override
  Future<ProductSearchPage> search({
    required String query,
    String? category,
    String? brand,
    String sort = 'relevance',
    Map<String, String> attributes = const {},
    String? ingredientInclude,
    String? ingredientExclude,
  }) async => ProductSearchPage(
    query: query,
    correctedQuery: null,
    count: 1,
    products: [product],
    facets: const {},
    attributeFacets: const [],
    backend: 'fixture',
    degraded: false,
    tookMs: 2,
    capabilities: const {'price': false, 'inventory': false},
  );
}

void main() {
  testWidgets('opens the published catalog and renders sourced product', (
    tester,
  ) async {
    final session = AuthSession(
      api: AuthApi('https://api.example.test'),
      store: EmptyStore(),
    );
    final catalog = FixtureCatalog();
    await tester.pumpWidget(
      ArayeshiApp(
        healthService: ConnectedHealth(),
        authSession: session,
        catalogRepository: catalog,
        discoveryRepository: FixtureDiscovery(catalog.productFixture),
      ),
    );
    await tester.pumpAndSettle();
    await tester.tap(find.byIcon(Icons.search));
    await tester.pumpAndSettle();

    expect(find.text('دقیق جست‌وجو کن؛ منبع را ببین.'), findsOneWidget);
    await tester.enterText(find.byType(SearchBar), 'رژ لب');
    await tester.testTextInput.receiveAction(TextInputAction.search);
    await tester.pumpAndSettle();
    expect(find.text('رژ لب منبع‌دار'), findsOneWidget);
    expect(find.text('نسخه 1 · D3'), findsOneWidget);
  });
}
