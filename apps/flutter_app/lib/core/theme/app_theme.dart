import 'package:flutter/material.dart';

abstract final class AppColors {
  static const canvas = Color(0xFFFCF8F5);
  static const surface = Color(0xFFFFFFFF);
  static const ink = Color(0xFF241B21);
  static const primary = Color(0xFF5B214D);
  static const accent = Color(0xFFD65A72);
  static const success = Color(0xFF19704B);
  static const darkCanvas = Color(0xFF171216);
  static const darkSurface = Color(0xFF211A20);
}

abstract final class AppTheme {
  static ThemeData get light => _build(
    brightness: Brightness.light,
    canvas: AppColors.canvas,
    surface: AppColors.surface,
  );

  static ThemeData get dark => _build(
    brightness: Brightness.dark,
    canvas: AppColors.darkCanvas,
    surface: AppColors.darkSurface,
  );

  static ThemeData _build({
    required Brightness brightness,
    required Color canvas,
    required Color surface,
  }) {
    final scheme = ColorScheme.fromSeed(
      seedColor: AppColors.primary,
      brightness: brightness,
      surface: surface,
    );
    return ThemeData(
      brightness: brightness,
      colorScheme: scheme,
      scaffoldBackgroundColor: canvas,
      useMaterial3: true,
      cardTheme: CardThemeData(
        color: surface,
        elevation: 0,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(24),
          side: BorderSide(color: scheme.outlineVariant),
        ),
      ),
      filledButtonTheme: FilledButtonThemeData(
        style: FilledButton.styleFrom(
          backgroundColor: AppColors.primary,
          foregroundColor: Colors.white,
          padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 16),
        ),
      ),
    );
  }
}
