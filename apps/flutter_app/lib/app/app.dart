import 'package:arayeshi/core/network/api_config.dart';
import 'package:arayeshi/core/theme/app_theme.dart';
import 'package:arayeshi/features/account/presentation/account_shell.dart';
import 'package:arayeshi/features/account/presentation/account_views.dart';
import 'package:arayeshi/features/auth/data/auth_api.dart';
import 'package:arayeshi/features/auth/data/secure_token_store.dart';
import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:arayeshi/features/auth/presentation/login_view.dart';
import 'package:arayeshi/features/catalog/data/catalog_repository.dart';
import 'package:arayeshi/features/catalog/presentation/catalog_views.dart';
import 'package:arayeshi/features/commerce/data/commerce_repository.dart';
import 'package:arayeshi/features/commerce/presentation/commerce_views.dart';
import 'package:arayeshi/features/discovery/data/discovery_repository.dart';
import 'package:arayeshi/features/discovery/presentation/discovery_account_view.dart';
import 'package:arayeshi/features/discovery/presentation/discovery_views.dart';
import 'package:arayeshi/features/engagement/data/engagement_repository.dart';
import 'package:arayeshi/features/engagement/presentation/engagement_views.dart';
import 'package:arayeshi/features/marketplace/data/marketplace_repository.dart';
import 'package:arayeshi/features/marketplace/presentation/marketplace_views.dart';
import 'package:arayeshi/features/operations/data/operations_repository.dart';
import 'package:arayeshi/features/operations/presentation/operations_views.dart';
import 'package:arayeshi/features/operations/presentation/store_management_view.dart';
import 'package:arayeshi/features/system/data/http_health_service.dart';
import 'package:arayeshi/features/system/domain/health_service.dart';
import 'package:arayeshi/features/system/presentation/home_view.dart';
import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';
import 'package:go_router/go_router.dart';

class ArayeshiApp extends StatefulWidget {
  const ArayeshiApp({
    super.key,
    this.healthService,
    this.authSession,
    this.catalogRepository,
    this.discoveryRepository,
    this.marketplaceRepository,
    this.commerceRepository,
    this.engagementRepository,
  });

  final HealthService? healthService;
  final AuthSession? authSession;
  final CatalogRepository? catalogRepository;
  final DiscoveryRepository? discoveryRepository;
  final MarketplaceRepository? marketplaceRepository;
  final CommerceRepository? commerceRepository;
  final EngagementRepository? engagementRepository;

  @override
  State<ArayeshiApp> createState() => _ArayeshiAppState();
}

class _ArayeshiAppState extends State<ArayeshiApp> {
  late final AuthSession session =
      widget.authSession ??
      AuthSession(api: AuthApi(ApiConfig.baseUrl), store: SecureTokenStore());
  late final CatalogRepository catalogRepository =
      widget.catalogRepository ?? HttpCatalogRepository(ApiConfig.baseUrl);
  late final DiscoveryRepository discoveryRepository =
      widget.discoveryRepository ?? HttpDiscoveryRepository(ApiConfig.baseUrl);
  late final MarketplaceRepository marketplaceRepository =
      widget.marketplaceRepository ??
      HttpMarketplaceRepository(ApiConfig.baseUrl);
  late final CommerceRepository commerceRepository =
      widget.commerceRepository ?? HttpCommerceRepository(ApiConfig.baseUrl);
  late final OperationsRepository operationsRepository =
      HttpOperationsRepository(
        ApiConfig.baseUrl,
        accessToken: () => session.accessToken,
      );
  late final EngagementRepository engagementRepository =
      widget.engagementRepository ??
      HttpEngagementRepository(
        ApiConfig.baseUrl,
        accessToken: () => session.accessToken,
      );
  late final GoRouter router = GoRouter(
    initialLocation: '/',
    refreshListenable: session,
    redirect: (context, state) {
      final protected =
          state.matchedLocation.startsWith('/account') ||
          state.matchedLocation.startsWith('/seller-workspace') ||
          state.matchedLocation.startsWith('/store-management');
      if (protected && session.status != AuthStatus.signedIn) return '/login';
      if (state.matchedLocation == '/login' &&
          session.status == AuthStatus.signedIn) {
        return '/account';
      }
      return null;
    },
    errorBuilder: (context, state) => Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Icon(Icons.route_outlined, size: 48),
            const SizedBox(height: 16),
            const Text('این مسیر پیدا نشد.'),
            TextButton(
              onPressed: () => context.go('/'),
              child: const Text('بازگشت به خانه'),
            ),
          ],
        ),
      ),
    ),
    routes: [
      GoRoute(
        path: '/',
        builder: (context, state) => HomeView(
          healthService:
              widget.healthService ?? HttpHealthService(ApiConfig.baseUrl),
        ),
      ),
      GoRoute(
        path: '/login',
        builder: (context, state) => LoginView(session: session),
      ),
      GoRoute(
        path: '/catalog',
        builder: (context, state) =>
            CatalogBrowseView(repository: catalogRepository),
      ),
      GoRoute(
        path: '/search',
        builder: (context, state) => DiscoverySearchView(
          repository: discoveryRepository,
          session: session,
          initialQuery: state.uri.queryParameters['q'] ?? '',
        ),
      ),
      GoRoute(
        path: '/discovery/capture',
        builder: (context, state) =>
            CaptureSearchView(repository: discoveryRepository),
      ),
      GoRoute(
        path: '/discovery/compare',
        builder: (context, state) => ComparisonView(
          repository: discoveryRepository,
          session: session,
          slugs: (state.uri.queryParameters['products'] ?? '')
              .split(',')
              .where((item) => item.isNotEmpty)
              .toList(),
        ),
      ),
      GoRoute(
        path: '/magazine',
        builder: (context, state) =>
            ContentListView(repository: discoveryRepository),
      ),
      GoRoute(
        path: '/magazine/:slug',
        builder: (context, state) => ContentDetailView(
          repository: discoveryRepository,
          slug: state.pathParameters['slug']!,
        ),
      ),
      GoRoute(
        path: '/catalog/category/:slug',
        builder: (context, state) => CatalogBrowseView(
          repository: catalogRepository,
          categorySlug: state.pathParameters['slug'],
        ),
      ),
      GoRoute(
        path: '/catalog/product/:slug',
        builder: (context, state) => ProductDetailView(
          repository: catalogRepository,
          marketplaceRepository: marketplaceRepository,
          commerceRepository: commerceRepository,
          engagementRepository: engagementRepository,
          slug: state.pathParameters['slug']!,
        ),
      ),
      GoRoute(
        path: '/cart',
        builder: (context, state) =>
            CommerceCartView(repository: commerceRepository),
      ),
      GoRoute(
        path: '/checkout',
        builder: (context, state) =>
            CommerceCheckoutView(repository: commerceRepository),
      ),
      GoRoute(
        path: '/orders/:number',
        builder: (context, state) => CommerceOrderView(
          repository: commerceRepository,
          number: state.pathParameters['number']!,
        ),
      ),
      GoRoute(
        path: '/care',
        builder: (context, state) => const OperationsHubView(),
      ),
      GoRoute(
        path: '/assistant',
        builder: (context, state) =>
            AssistantView(repository: operationsRepository),
      ),
      GoRoute(
        path: '/requests',
        builder: (context, state) => OperationFormView(
          repository: operationsRepository,
          kind: 'request',
        ),
      ),
      GoRoute(
        path: '/support',
        builder: (context, state) => OperationFormView(
          repository: operationsRepository,
          kind: 'support',
        ),
      ),
      GoRoute(
        path: '/returns',
        builder: (context, state) =>
            const AccountOperationView(kind: 'returns'),
      ),
      GoRoute(
        path: '/loyalty',
        builder: (context, state) =>
            const AccountOperationView(kind: 'loyalty'),
      ),
      GoRoute(
        path: '/feedback',
        builder: (context, state) =>
            FeedbackView(repository: engagementRepository),
      ),
      GoRoute(
        path: '/catalog/brand/:slug',
        builder: (context, state) => BrandDetailView(
          repository: catalogRepository,
          slug: state.pathParameters['slug']!,
        ),
      ),
      ShellRoute(
        builder: (context, state, child) => AccountShell(child: child),
        routes: [
          GoRoute(
            path: '/account',
            builder: (context, state) => AccountOverview(session: session),
          ),
          GoRoute(
            path: '/account/profile',
            builder: (context, state) => ProfileView(session: session),
          ),
          GoRoute(
            path: '/account/discovery',
            builder: (context, state) => DiscoveryAccountView(session: session),
          ),
          GoRoute(
            path: '/account/addresses',
            builder: (context, state) => AddressesView(session: session),
          ),
          GoRoute(
            path: '/account/security',
            builder: (context, state) => SecurityView(session: session),
          ),
          GoRoute(
            path: '/account/privacy',
            builder: (context, state) => PrivacyView(session: session),
          ),
          GoRoute(
            path: '/account/seller',
            builder: (context, state) => SellerApplicationView(
              session: session,
              repository: marketplaceRepository,
            ),
          ),
        ],
      ),
      GoRoute(
        path: '/seller-workspace',
        builder: (context, state) => SellerWorkspaceView(
          session: session,
          repository: marketplaceRepository,
        ),
      ),
      GoRoute(
        path: '/store-management',
        builder: (context, state) => StoreManagementView(session: session),
      ),
    ],
  );

  @override
  void initState() {
    super.initState();
    session.initialize();
  }

  @override
  void dispose() {
    router.dispose();
    if (widget.authSession == null) session.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => MaterialApp.router(
    title: 'آرایشی',
    debugShowCheckedModeBanner: false,
    locale: const Locale('fa'),
    supportedLocales: const [Locale('fa'), Locale('en')],
    localizationsDelegates: const [
      GlobalMaterialLocalizations.delegate,
      GlobalWidgetsLocalizations.delegate,
      GlobalCupertinoLocalizations.delegate,
    ],
    theme: AppTheme.light,
    darkTheme: AppTheme.dark,
    themeMode: ThemeMode.system,
    routerConfig: router,
  );
}
