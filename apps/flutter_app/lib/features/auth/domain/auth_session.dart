import 'dart:io';

import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/auth/domain/token_store.dart';
import 'package:flutter/foundation.dart';

enum AuthStatus { checking, signedOut, otpRequested, mfaRequired, signedIn }

final class AuthSession extends ChangeNotifier {
  AuthSession({required this.api, required this.store});

  final AuthApi api;
  final TokenStore store;
  AuthStatus status = AuthStatus.checking;
  String? accessToken;
  String? refreshToken;
  String? challengeId;
  String? preauthToken;
  String? mfaMethodId;
  String? enrollmentSecret;
  List<String> newRecoveryCodes = const [];
  String? errorMessage;
  bool busy = false;

  Future<void> initialize() async {
    try {
      accessToken = await store.readAccessToken();
      refreshToken = await store.readRefreshToken();
      if (accessToken != null) {
        await api.get('/me/', accessToken: accessToken!);
        status = AuthStatus.signedIn;
      } else {
        status = AuthStatus.signedOut;
      }
    } catch (_) {
      await store.clear().catchError((_) {});
      accessToken = null;
      refreshToken = null;
      status = AuthStatus.signedOut;
    }
    notifyListeners();
  }

  Future<bool> requestOtp(String identifier) => _run(() async {
    final result = await api.post('/auth/otp/request/', {
      'identifier': identifier,
      'purpose': 'login',
    });
    challengeId = result['challenge_id']?.toString();
    status = AuthStatus.otpRequested;
  });

  Future<bool> verifyOtp(String code) => _run(() async {
    final result = await api.post('/auth/otp/verify/', {
      'challenge_id': challengeId,
      'code': code,
      'client_type': 'mobile',
      'device': {
        'fingerprint': '${Platform.operatingSystem}:${Platform.localHostname}',
        'name': Platform.localHostname.isEmpty
            ? 'دستگاه من'
            : Platform.localHostname,
        'platform': _platform,
        'app_version': '0.1.0',
      },
    });
    if (result['mfa_required'] == true) {
      preauthToken = result['preauth_token']?.toString();
      status = AuthStatus.mfaRequired;
      if (result['mfa_enrollment_required'] == true) {
        await enrollMfa(notify: false);
      }
    } else {
      await _acceptTokens(result);
    }
  });

  Future<void> enrollMfa({bool notify = true}) async {
    final result = await api.post('/auth/mfa/totp/enroll/', {
      'preauth_token': preauthToken,
    });
    mfaMethodId = result['method_id']?.toString();
    enrollmentSecret = result['secret']?.toString();
    if (notify) notifyListeners();
  }

  Future<bool> verifyMfa(String code) => _run(() async {
    final result = await api.post('/auth/mfa/verify/', {
      'preauth_token': preauthToken,
      if (mfaMethodId != null) 'method_id': mfaMethodId,
      'code': code,
      'client_type': 'mobile',
    });
    newRecoveryCodes = (result['recovery_codes'] as List<dynamic>? ?? const [])
        .map((item) => item.toString())
        .toList(growable: false);
    await _acceptTokens(result);
  });

  Future<void> logout() async {
    if (accessToken != null) {
      await api
          .post('/auth/logout/', {}, accessToken: accessToken)
          .catchError((_) => <String, dynamic>{});
    }
    await store.clear();
    accessToken = null;
    refreshToken = null;
    status = AuthStatus.signedOut;
    notifyListeners();
  }

  void resetLogin() {
    challengeId = null;
    preauthToken = null;
    mfaMethodId = null;
    enrollmentSecret = null;
    errorMessage = null;
    status = AuthStatus.signedOut;
    notifyListeners();
  }

  Future<void> _acceptTokens(Map<String, dynamic> result) async {
    accessToken = result['access_token']?.toString();
    refreshToken = result['refresh_token']?.toString();
    if (accessToken == null || refreshToken == null) {
      throw const ApiProblem('پاسخ نشست معتبر نیست.');
    }
    await store.write(accessToken: accessToken!, refreshToken: refreshToken!);
    status = AuthStatus.signedIn;
  }

  Future<bool> _run(Future<void> Function() operation) async {
    busy = true;
    errorMessage = null;
    notifyListeners();
    try {
      await operation();
      return true;
    } on ApiProblem catch (error) {
      errorMessage = error.message;
      return false;
    } catch (_) {
      errorMessage = 'ارتباط امن برقرار نشد. اتصال خود را بررسی کنید.';
      return false;
    } finally {
      busy = false;
      notifyListeners();
    }
  }

  String get _platform {
    if (Platform.isAndroid) return 'android';
    if (Platform.isIOS) return 'ios';
    if (Platform.isWindows) return 'windows';
    return 'unknown';
  }
}
