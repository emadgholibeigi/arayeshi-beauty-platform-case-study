import 'package:arayeshi/app/app.dart';
import 'package:arayeshi/features/system/domain/health_service.dart';
import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:arayeshi/features/auth/domain/token_store.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

final class _ConnectedHealthService implements HealthService {
  @override
  Future<bool> isLive() async => true;
}

final class _EmptyTokenStore implements TokenStore {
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

void main() {
  testWidgets('renders the RTL phase-one shell and API status', (tester) async {
    final session = AuthSession(
      api: AuthApi('https://api.example.test'),
      store: _EmptyTokenStore(),
    );
    await tester.pumpWidget(
      ArayeshiApp(
        healthService: _ConnectedHealthService(),
        authSession: session,
      ),
    );
    await tester.pumpAndSettle();

    expect(find.text('زیبایی را دقیق‌تر انتخاب کن.'), findsOneWidget);
    expect(find.text('API متصل است'), findsOneWidget);
    expect(find.byIcon(Icons.fact_check_outlined), findsOneWidget);
    expect(find.text('ورود و حساب من'), findsOneWidget);
    expect(
      Directionality.of(tester.element(find.text('آرایشی'))),
      TextDirection.rtl,
    );
  });
}
