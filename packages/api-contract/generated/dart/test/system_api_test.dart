import 'package:test/test.dart';
import 'package:arayeshi_api/arayeshi_api.dart';


/// tests for SystemApi
void main() {
  final instance = ArayeshiApi().getSystemApi();

  group(SystemApi, () {
    // Process liveness
    //
    //Future<LiveHealth> healthLive() async
    test('test healthLive', () async {
      // TODO
    });

    // Dependency readiness
    //
    //Future<ReadyHealth> healthReady() async
    test('test healthReady', () async {
      // TODO
    });

  });
}
