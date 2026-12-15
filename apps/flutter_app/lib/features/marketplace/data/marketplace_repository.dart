import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/marketplace/domain/marketplace_models.dart';

abstract interface class MarketplaceRepository {
  Future<ProductOffers> productOffers(String slug);
  Future<List<SellerApplicationSummary>> applications(String accessToken);
  Future<SellerApplicationSummary> createApplication(
    String accessToken,
    Map<String, dynamic> payload,
  );
  Future<SellerApplicationSummary> submitApplication(
    String accessToken,
    String applicationId,
  );
  Future<Map<String, dynamic>> appealApplication(
    String accessToken,
    String applicationId,
    String reason,
  );
  Future<List<Map<String, dynamic>>> sellerWorkspaces(String accessToken);
  Future<List<Map<String, dynamic>>> sellerAppeals(String accessToken);
  Future<Map<String, dynamic>> appealSeller(
    String accessToken,
    String sellerId,
    String reason,
  );
  Future<Map<String, dynamic>> uploadSellerDocument(
    String accessToken, {
    required List<int> bytes,
    required String filename,
    required String contentType,
  });
  Future<Map<String, dynamic>> attachSellerDocument(
    String accessToken, {
    required String applicationId,
    required String uploadId,
    required String documentType,
  });
  Future<Map<String, dynamic>> sellerDashboard(String accessToken);
  Future<List<Map<String, dynamic>>> sellerOffers(String accessToken);
  Future<List<Map<String, dynamic>>> inventory(String accessToken);
  Future<List<Map<String, dynamic>>> catalogItems(String accessToken);
  Future<List<Map<String, dynamic>>> catalogRequests(String accessToken);
  Future<Map<String, dynamic>> createCatalogRequest(
    String accessToken,
    Map<String, dynamic> payload,
  );
  Future<List<Map<String, dynamic>>> sellerMembers(String accessToken);
  Future<Map<String, dynamic>> adjustInventory(
    String accessToken,
    Map<String, dynamic> payload,
  );
}

final class HttpMarketplaceRepository implements MarketplaceRepository {
  HttpMarketplaceRepository(String baseUrl) : _api = AuthApi(baseUrl);

  final AuthApi _api;

  @override
  Future<ProductOffers> productOffers(String slug) async {
    final payload =
        await _api.get('/catalog/products/${Uri.encodeComponent(slug)}/offers/')
            as Map<String, dynamic>;
    return ProductOffers.fromJson(payload);
  }

  @override
  Future<List<SellerApplicationSummary>> applications(
    String accessToken,
  ) async {
    final payload =
        await _api.get('/seller/applications/', accessToken: accessToken)
            as List<dynamic>;
    return payload
        .whereType<Map<String, dynamic>>()
        .map(SellerApplicationSummary.fromJson)
        .toList();
  }

  @override
  Future<SellerApplicationSummary> createApplication(
    String accessToken,
    Map<String, dynamic> payload,
  ) async => SellerApplicationSummary.fromJson(
    await _api.post('/seller/applications/', payload, accessToken: accessToken),
  );

  @override
  Future<SellerApplicationSummary> submitApplication(
    String accessToken,
    String applicationId,
  ) async => SellerApplicationSummary.fromJson(
    await _api.post('/seller/applications/$applicationId/submit/', {
      'contract_accepted': true,
    }, accessToken: accessToken),
  );

  @override
  Future<Map<String, dynamic>> appealApplication(
    String accessToken,
    String applicationId,
    String reason,
  ) => _api.post('/seller/applications/$applicationId/appeal/', {
    'reason': reason,
  }, accessToken: accessToken);

  @override
  Future<List<Map<String, dynamic>>> sellerWorkspaces(
    String accessToken,
  ) async =>
      (await _api.get('/seller/workspaces/', accessToken: accessToken)
              as List<dynamic>)
          .whereType<Map<String, dynamic>>()
          .toList();

  @override
  Future<List<Map<String, dynamic>>> sellerAppeals(String accessToken) async =>
      (await _api.get('/seller/appeals/', accessToken: accessToken)
              as List<dynamic>)
          .whereType<Map<String, dynamic>>()
          .toList();

  @override
  Future<Map<String, dynamic>> appealSeller(
    String accessToken,
    String sellerId,
    String reason,
  ) => _api.post('/seller/appeals/', {
    'seller_id': sellerId,
    'reason': reason,
  }, accessToken: accessToken);

  @override
  Future<Map<String, dynamic>> uploadSellerDocument(
    String accessToken, {
    required List<int> bytes,
    required String filename,
    required String contentType,
  }) => _api.postMultipart(
    '/uploads/',
    bytes: bytes,
    filename: filename,
    contentType: contentType,
    fieldName: 'file',
    fields: const {'purpose': 'seller_document'},
    accessToken: accessToken,
  );

  @override
  Future<Map<String, dynamic>> attachSellerDocument(
    String accessToken, {
    required String applicationId,
    required String uploadId,
    required String documentType,
  }) => _api.post('/seller/applications/$applicationId/documents/', {
    'upload_id': uploadId,
    'document_type': documentType,
  }, accessToken: accessToken);

  @override
  Future<Map<String, dynamic>> sellerDashboard(String accessToken) async =>
      await _api.get('/seller/dashboard/', accessToken: accessToken)
          as Map<String, dynamic>;

  @override
  Future<List<Map<String, dynamic>>> sellerOffers(String accessToken) async =>
      (await _api.get('/seller/offers/', accessToken: accessToken)
              as List<dynamic>)
          .whereType<Map<String, dynamic>>()
          .toList();

  @override
  Future<List<Map<String, dynamic>>> inventory(String accessToken) async =>
      (await _api.get('/seller/inventory/', accessToken: accessToken)
              as List<dynamic>)
          .whereType<Map<String, dynamic>>()
          .toList();

  @override
  Future<Map<String, dynamic>> adjustInventory(
    String accessToken,
    Map<String, dynamic> payload,
  ) => _api.post(
    '/seller/inventory/adjustments/',
    payload,
    accessToken: accessToken,
  );

  @override
  Future<List<Map<String, dynamic>>> catalogItems(String accessToken) async =>
      (await _api.get('/seller/catalog/search/?q=', accessToken: accessToken)
              as List<dynamic>)
          .whereType<Map<String, dynamic>>()
          .toList();

  @override
  Future<List<Map<String, dynamic>>> catalogRequests(
    String accessToken,
  ) async =>
      (await _api.get(
                '/seller/catalog/change-requests/',
                accessToken: accessToken,
              )
              as List<dynamic>)
          .whereType<Map<String, dynamic>>()
          .toList();

  @override
  Future<Map<String, dynamic>> createCatalogRequest(
    String accessToken,
    Map<String, dynamic> payload,
  ) => _api.post(
    '/seller/catalog/change-requests/',
    payload,
    accessToken: accessToken,
  );

  @override
  Future<List<Map<String, dynamic>>> sellerMembers(String accessToken) async =>
      (await _api.get('/seller/members/', accessToken: accessToken)
              as List<dynamic>)
          .whereType<Map<String, dynamic>>()
          .toList();
}
