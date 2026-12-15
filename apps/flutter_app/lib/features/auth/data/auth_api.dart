import 'dart:convert';

import 'package:http/http.dart' as http;
import 'package:http_parser/http_parser.dart';

final class ApiProblem implements Exception {
  const ApiProblem(
    this.message, {
    this.code = 'request_failed',
    this.status = 0,
  });
  final String message;
  final String code;
  final int status;
  @override
  String toString() => message;
}

final class AuthApi {
  AuthApi(this.baseUrl, {http.Client? client})
    : _client = client ?? http.Client();

  final String baseUrl;
  final http.Client _client;

  Future<Map<String, dynamic>> post(
    String path,
    Map<String, dynamic> payload, {
    String? accessToken,
    Map<String, String> headers = const {},
  }) async =>
      (await _request(
            'POST',
            path,
            payload: payload,
            accessToken: accessToken,
            headers: headers,
          ))
          as Map<String, dynamic>;

  Future<dynamic> get(String path, {String? accessToken}) =>
      _request('GET', path, accessToken: accessToken);

  Future<dynamic> patch(
    String path,
    Map<String, dynamic> payload, {
    required String accessToken,
  }) => _request('PATCH', path, payload: payload, accessToken: accessToken);

  Future<dynamic> delete(String path, {required String accessToken}) =>
      _request('DELETE', path, accessToken: accessToken);

  Future<Map<String, dynamic>> postFile(
    String path, {
    required List<int> bytes,
    required String filename,
    required String contentType,
  }) => postMultipart(
    path,
    bytes: bytes,
    filename: filename,
    contentType: contentType,
    fieldName: 'image',
  );

  Future<Map<String, dynamic>> postMultipart(
    String path, {
    required List<int> bytes,
    required String filename,
    required String contentType,
    required String fieldName,
    Map<String, String> fields = const {},
    String? accessToken,
  }) async {
    final request = http.MultipartRequest('POST', Uri.parse('$baseUrl$path'));
    request.headers['Accept'] = 'application/json';
    if (accessToken != null) {
      request.headers['Authorization'] = 'Bearer $accessToken';
    }
    request.fields.addAll(fields);
    request.files.add(
      http.MultipartFile.fromBytes(
        fieldName,
        bytes,
        filename: filename,
        contentType: MediaType.parse(contentType),
      ),
    );
    final response = await http.Response.fromStream(
      await _client.send(request),
    );
    final decoded = response.body.isEmpty ? null : jsonDecode(response.body);
    if (response.statusCode < 200 || response.statusCode >= 300) {
      final problem = decoded is Map<String, dynamic>
          ? decoded
          : const <String, dynamic>{};
      throw ApiProblem(
        problem['message']?.toString() ?? 'فایل پردازش نشد.',
        code: problem['code']?.toString() ?? 'file_failed',
        status: response.statusCode,
      );
    }
    return decoded as Map<String, dynamic>;
  }

  Future<dynamic> _request(
    String method,
    String path, {
    Map<String, dynamic>? payload,
    String? accessToken,
    Map<String, String> headers = const {},
  }) async {
    final request = http.Request(method, Uri.parse('$baseUrl$path'));
    request.headers.addAll({'Accept': 'application/json', ...headers});
    if (payload != null) {
      request.headers['Content-Type'] = 'application/json';
      request.body = jsonEncode(payload);
    }
    if (accessToken != null) {
      request.headers['Authorization'] = 'Bearer $accessToken';
    }
    final streamed = await _client.send(request);
    final response = await http.Response.fromStream(streamed);
    final decoded = response.body.isEmpty ? null : jsonDecode(response.body);
    if (response.statusCode < 200 || response.statusCode >= 300) {
      final problem = decoded is Map<String, dynamic>
          ? decoded
          : const <String, dynamic>{};
      throw ApiProblem(
        problem['message']?.toString() ??
            'درخواست انجام نشد. دوباره تلاش کنید.',
        code: problem['code']?.toString() ?? 'request_failed',
        status: response.statusCode,
      );
    }
    return decoded;
  }
}
