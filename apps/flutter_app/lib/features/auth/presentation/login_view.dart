import 'package:arayeshi/core/theme/app_theme.dart';
import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

class LoginView extends StatefulWidget {
  const LoginView({required this.session, super.key});

  final AuthSession session;

  @override
  State<LoginView> createState() => _LoginViewState();
}

class _LoginViewState extends State<LoginView> {
  final identifier = TextEditingController();
  final code = TextEditingController();

  @override
  void dispose() {
    identifier.dispose();
    code.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('ورود امن')),
    body: SafeArea(
      child: Center(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(24),
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 480),
            child: ListenableBuilder(
              listenable: widget.session,
              builder: (context, _) => Card(
                child: Padding(
                  padding: const EdgeInsets.all(24),
                  child: AnimatedSwitcher(
                    duration: const Duration(milliseconds: 220),
                    child: _step(context),
                  ),
                ),
              ),
            ),
          ),
        ),
      ),
    ),
  );

  Widget _step(BuildContext context) {
    final session = widget.session;
    if (session.status == AuthStatus.signedIn) {
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted) context.go('/account');
      });
    }
    return Form(
      key: ValueKey(session.status),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            'IDENTITY · PHASE 1',
            style: TextStyle(
              color: AppColors.accent,
              fontWeight: FontWeight.w800,
            ),
          ),
          const SizedBox(height: 12),
          Text(
            _title,
            style: Theme.of(
              context,
            ).textTheme.headlineMedium?.copyWith(fontWeight: FontWeight.w900),
          ),
          const SizedBox(height: 24),
          if (session.status == AuthStatus.signedOut ||
              session.status == AuthStatus.checking)
            TextFormField(
              controller: identifier,
              textDirection: TextDirection.ltr,
              keyboardType: TextInputType.emailAddress,
              autofillHints: const [AutofillHints.username],
              decoration: const InputDecoration(
                labelText: 'ایمیل یا موبایل',
                border: OutlineInputBorder(),
              ),
            ),
          if (session.status == AuthStatus.otpRequested)
            TextFormField(
              controller: code,
              textDirection: TextDirection.ltr,
              keyboardType: TextInputType.number,
              maxLength: 6,
              autofillHints: const [AutofillHints.oneTimeCode],
              decoration: const InputDecoration(
                labelText: 'کد شش‌رقمی',
                border: OutlineInputBorder(),
              ),
            ),
          if (session.status == AuthStatus.mfaRequired) ...[
            if (session.enrollmentSecret != null)
              Container(
                padding: const EdgeInsets.all(16),
                decoration: BoxDecoration(
                  color: Theme.of(context).colorScheme.surfaceContainerHighest,
                  borderRadius: BorderRadius.circular(16),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text('کلید Authenticator'),
                    const SizedBox(height: 8),
                    SelectableText(
                      session.enrollmentSecret!,
                      textDirection: TextDirection.ltr,
                      style: const TextStyle(fontWeight: FontWeight.bold),
                    ),
                  ],
                ),
              ),
            const SizedBox(height: 16),
            TextFormField(
              controller: code,
              textDirection: TextDirection.ltr,
              autofillHints: const [AutofillHints.oneTimeCode],
              decoration: const InputDecoration(
                labelText: 'Authenticator یا Recovery Code',
                border: OutlineInputBorder(),
              ),
            ),
          ],
          const SizedBox(height: 16),
          FilledButton(
            onPressed: session.busy ? null : _submit,
            child: Text(session.busy ? 'در حال بررسی…' : _action),
          ),
          if (session.status != AuthStatus.signedOut &&
              session.status != AuthStatus.checking)
            TextButton(
              onPressed: session.busy
                  ? null
                  : () {
                      session.resetLogin();
                      code.clear();
                    },
              child: const Text('شروع دوباره'),
            ),
          if (session.errorMessage != null)
            Padding(
              padding: const EdgeInsets.only(top: 12),
              child: Text(
                session.errorMessage!,
                style: TextStyle(color: Theme.of(context).colorScheme.error),
                semanticsLabel: 'خطا: ${session.errorMessage}',
              ),
            ),
          const Divider(height: 32),
          Text(
            'مقادیر هویتی رمزگذاری و نشست در Secure Storage دستگاه نگهداری می‌شود.',
            style: Theme.of(context).textTheme.bodySmall,
          ),
        ],
      ),
    );
  }

  String get _title => switch (widget.session.status) {
    AuthStatus.otpRequested => 'کد یک‌بارمصرف را وارد کنید',
    AuthStatus.mfaRequired => 'تأیید دومرحله‌ای',
    _ => 'به فضای شخصی خود وارد شوید',
  };

  String get _action => switch (widget.session.status) {
    AuthStatus.otpRequested => 'ورود امن',
    AuthStatus.mfaRequired => 'تأیید MFA',
    _ => 'دریافت کد',
  };

  Future<void> _submit() async {
    FocusScope.of(context).unfocus();
    final session = widget.session;
    if (session.status == AuthStatus.otpRequested) {
      await session.verifyOtp(code.text.trim());
    } else if (session.status == AuthStatus.mfaRequired) {
      await session.verifyMfa(code.text.trim());
    } else {
      await session.requestOtp(identifier.text.trim());
    }
  }
}
