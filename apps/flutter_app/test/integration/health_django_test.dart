import 'package:arayeshi/features/system/data/http_health_service.dart';
import 'package:flutter_test/flutter_test.dart';

const runDjangoE2E = bool.fromEnvironment('RUN_DJANGO_E2E');

void main() {
  test(
    'reads the live contract from a running Django instance',
    () async {
      final service = HttpHealthService('http://127.0.0.1:8000/api/v1');

      expect(await service.isLive(), isTrue);
    },
    skip: runDjangoE2E
        ? false
        : 'Enable with RUN_DJANGO_E2E against local Django.',
  );
}
