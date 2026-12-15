import 'package:arayeshi/features/system/domain/health_service.dart';
import 'package:arayeshi/features/system/domain/health_status.dart';
import 'package:flutter/foundation.dart';

final class HomeViewModel extends ChangeNotifier {
  HomeViewModel(this._healthService);

  final HealthService _healthService;
  HealthStatus status = HealthStatus.checking;

  Future<void> checkHealth() async {
    status = HealthStatus.checking;
    notifyListeners();
    status = await _healthService.isLive()
        ? HealthStatus.connected
        : HealthStatus.unavailable;
    notifyListeners();
  }
}
