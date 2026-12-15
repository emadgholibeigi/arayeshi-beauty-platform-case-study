import 'dart:convert';
import 'dart:io';

import 'package:arayeshi/features/system/domain/health_service.dart';

final class HttpHealthService implements HealthService {
  HttpHealthService(this.baseUrl);

  final String baseUrl;

  @override
  Future<bool> isLive() async {
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 3);
    try {
      final request = await client.getUrl(Uri.parse('$baseUrl/health/live/'));
      final response = await request.close();
      final body = await response.transform(utf8.decoder).join();
      if (response.statusCode != HttpStatus.ok) return false;
      final payload = jsonDecode(body);
      return payload is Map<String, dynamic> && payload['status'] == 'ok';
    } on Object {
      return false;
    } finally {
      client.close(force: true);
    }
  }
}
