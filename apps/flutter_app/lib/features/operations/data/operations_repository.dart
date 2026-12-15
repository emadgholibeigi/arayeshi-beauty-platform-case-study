import 'dart:convert';

import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/operations/domain/operations_models.dart';
import 'package:http/http.dart' as http;

abstract interface class OperationsRepository {
  Future<AssistantResult> ask(String question);
  Future<OperationReceipt> requestProduct({
    required String type,
    required String name,
    required String brand,
    required String note,
  });
  Future<OperationReceipt> createTicket({
    required String category,
    required String severity,
    required String subject,
    required String message,
  });
}

final class HttpOperationsRepository implements OperationsRepository {
  HttpOperationsRepository(
    this.baseUrl, {
    this.accessToken,
    http.Client? client,
  }) : _client = client ?? http.Client();

  final String baseUrl;
  final String? Function()? accessToken;
  final http.Client _client;
  final String _assistantSession =
      'flutter-assistant-${DateTime.now().microsecondsSinceEpoch}';
  String? _conversationId;

  Future<Map<String, dynamic>> _request(
    String path,
    Map<String, dynamic> body, {
    Map<String, String> headers = const {},
    bool authenticated = false,
  }) async {
    final token = accessToken?.call();
    if (authenticated && (token == null || token.isEmpty)) {
      throw const ApiProblem('برای ادامه ابتدا وارد حساب شوید.');
    }
    final response = await _client.post(
      Uri.parse('$baseUrl$path'),
      headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json',
        if (token != null && token.isNotEmpty) 'Authorization': 'Bearer $token',
        ...headers,
      },
      body: jsonEncode(body),
    );
    final decoded = response.body.isEmpty ? null : jsonDecode(response.body);
    if (response.statusCode < 200 || response.statusCode >= 300) {
      final problem = decoded is Map<String, dynamic>
          ? decoded
          : const <String, dynamic>{};
      throw ApiProblem(
        problem['message']?.toString() ?? 'درخواست انجام نشد.',
        status: response.statusCode,
        code: problem['code']?.toString() ?? 'operations_failed',
      );
    }
    return decoded is Map<String, dynamic> ? decoded : const {};
  }

  @override
  Future<AssistantResult> ask(String question) async {
    final result = AssistantResult.fromJson(
      await _request(
        '/operations/assistant/ask/',
        {
          'question': question,
          'locale': 'fa',
          'memory_consent': false,
          if (_conversationId != null) 'conversation_id': _conversationId,
        },
        headers: {'X-Assistant-Session': _assistantSession},
      ),
    );
    if (result.conversationId.isNotEmpty) {
      _conversationId = result.conversationId;
    }
    return result;
  }

  @override
  Future<OperationReceipt> requestProduct({
    required String type,
    required String name,
    required String brand,
    required String note,
  }) async => OperationReceipt.fromJson(
    await _request('/operations/sourcing/', {
      'request_type': type,
      'name': name,
      'brand_name': brand,
      'market': 'IR',
      'visibility': 'private',
      'details': {'note': note},
    }, authenticated: true),
  );

  @override
  Future<OperationReceipt> createTicket({
    required String category,
    required String severity,
    required String subject,
    required String message,
  }) async => OperationReceipt.fromJson(
    await _request('/operations/support/tickets/', {
      'category': category,
      'severity': severity,
      'subject': subject,
      'message': message,
      'channel': 'in_app',
    }, authenticated: true),
  );
}
