import 'dart:convert';

import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/engagement/domain/engagement_models.dart';
import 'package:http/http.dart' as http;

abstract interface class EngagementRepository {
  Future<ProductEngagement> product(String slug);
  Future<FeedbackReceipt> submitFeedback({
    required String category,
    required String body,
    required String severity,
  });
}

final class HttpEngagementRepository implements EngagementRepository {
  HttpEngagementRepository(
    this.baseUrl, {
    this.accessToken,
    http.Client? client,
  }) : _client = client ?? http.Client();

  final String baseUrl;
  final String? Function()? accessToken;
  final http.Client _client;

  Future<Map<String, dynamic>> _get(String path) async {
    final response = await _client.get(
      Uri.parse('$baseUrl$path'),
      headers: const {'Accept': 'application/json'},
    );
    return _decode(response);
  }

  Future<Map<String, dynamic>> _post(
    String path,
    Map<String, dynamic> body,
  ) async {
    final token = accessToken?.call();
    final response = await _client.post(
      Uri.parse('$baseUrl$path'),
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json',
        if (token != null && token.isNotEmpty) 'Authorization': 'Bearer $token',
      },
      body: jsonEncode(body),
    );
    return _decode(response);
  }

  Map<String, dynamic> _decode(http.Response response) {
    final decoded = response.body.isEmpty ? null : jsonDecode(response.body);
    if (response.statusCode < 200 || response.statusCode >= 300) {
      final problem = decoded is Map<String, dynamic>
          ? decoded
          : const <String, dynamic>{};
      throw ApiProblem(
        problem['message']?.toString() ?? 'درخواست انجام نشد.',
        status: response.statusCode,
        code: problem['code']?.toString() ?? 'engagement_failed',
      );
    }
    return decoded is Map<String, dynamic> ? decoded : const {};
  }

  @override
  Future<ProductEngagement> product(String slug) async {
    final values = await Future.wait([
      _get('/engagement/products/$slug/reviews/'),
      _get('/engagement/products/$slug/questions/'),
      _get('/engagement/products/$slug/visual-options/'),
    ]);
    return ProductEngagement(
      reviews: (values[0]['results'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .map(ProductReview.fromJson)
          .toList(growable: false),
      questions: (values[1]['results'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .map(ProductQuestion.fromJson)
          .toList(growable: false),
      visualOptions: (values[2]['results'] as List<dynamic>? ?? const [])
          .whereType<Map<String, dynamic>>()
          .map(ProductVisualOption.fromJson)
          .toList(growable: false),
      visualDisclaimer: values[2]['disclaimer']?.toString() ?? '',
      cameraAlternative: values[2]['camera_alternative']?.toString() ?? '',
    );
  }

  @override
  Future<FeedbackReceipt> submitFeedback({
    required String category,
    required String body,
    required String severity,
  }) async => FeedbackReceipt.fromJson(
    await _post('/engagement/feedback/', {
      'source': 'in_app',
      'category': category,
      'body': body,
      'severity': severity,
      'segment': 'flutter',
      'evidence': <Map<String, dynamic>>[],
    }),
  );
}
