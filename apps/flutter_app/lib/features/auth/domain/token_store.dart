abstract interface class TokenStore {
  Future<String?> readAccessToken();
  Future<String?> readRefreshToken();
  Future<void> write({
    required String accessToken,
    required String refreshToken,
  });
  Future<void> clear();
}
