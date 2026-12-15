import 'dart:convert';

import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:arayeshi/features/auth/domain/token_store.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';

final class _MemoryStore implements TokenStore {
  String? access;
  String? refresh;
  @override
  Future<void> clear() async {
    access = null;
    refresh = null;
  }

  @override
  Future<String?> readAccessToken() async => access;
  @override
  Future<String?> readRefreshToken() async => refresh;
  @override
  Future<void> write({
    required String accessToken,
    required String refreshToken,
  }) async {
    access = accessToken;
    refresh = refreshToken;
  }
}

void main() {
  test(
    'OTP login stores only opaque tokens in the secure store abstraction',
    () async {
      final store = _MemoryStore();
      final client = MockClient((request) async {
        if (request.url.path.endsWith('/auth/otp/request/')) {
          return http.Response(
            jsonEncode({
              'challenge_id': '00000000-0000-0000-0000-000000000001',
              'expires_in': 300,
            }),
            202,
          );
        }
        if (request.url.path.endsWith('/auth/otp/verify/')) {
          final body = jsonDecode(request.body) as Map<String, dynamic>;
          expect(body['client_type'], 'mobile');
          expect(body['device'], isA<Map<String, dynamic>>());
          return http.Response(
            jsonEncode({
              'mfa_required': false,
              'access_token': 'opaque-access',
              'refresh_token': 'opaque-refresh',
            }),
            200,
          );
        }
        return http.Response('{}', 404);
      });
      final session = AuthSession(
        api: AuthApi('https://api.example.test/api/v1', client: client),
        store: store,
      );
      await session.initialize();
      expect(session.status, AuthStatus.signedOut);
      expect(await session.requestOtp('person@example.com'), isTrue);
      expect(session.status, AuthStatus.otpRequested);
      expect(await session.verifyOtp('123456'), isTrue);
      expect(session.status, AuthStatus.signedIn);
      expect(store.access, 'opaque-access');
      expect(store.refresh, 'opaque-refresh');
    },
  );
}
