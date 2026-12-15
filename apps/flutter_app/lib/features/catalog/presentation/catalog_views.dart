import 'package:arayeshi/core/theme/app_theme.dart';
import 'package:arayeshi/features/catalog/data/catalog_repository.dart';
import 'package:arayeshi/features/catalog/domain/catalog_models.dart';
import 'package:arayeshi/features/commerce/data/commerce_repository.dart';
import 'package:arayeshi/features/marketplace/data/marketplace_repository.dart';
import 'package:arayeshi/features/marketplace/domain/marketplace_models.dart';
import 'package:arayeshi/features/engagement/data/engagement_repository.dart';
import 'package:arayeshi/features/engagement/presentation/engagement_views.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

class CatalogBrowseView extends StatefulWidget {
  const CatalogBrowseView({
    required this.repository,
    this.categorySlug,
    super.key,
  });

  final CatalogRepository repository;
  final String? categorySlug;

  @override
  State<CatalogBrowseView> createState() => _CatalogBrowseViewState();
}

class _CatalogBrowseViewState extends State<CatalogBrowseView> {
  late Future<(List<CatalogCategory>, List<CatalogProduct>)> result;

  @override
  void initState() {
    super.initState();
    result = _load();
  }

  Future<(List<CatalogCategory>, List<CatalogProduct>)> _load() async => (
    await widget.repository.categories(),
    await widget.repository.products(category: widget.categorySlug),
  );

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(
      title: const Text('کاتالوگ منبع‌دار'),
      actions: [
        IconButton(
          tooltip: 'خانه',
          onPressed: () => context.go('/'),
          icon: const Icon(Icons.home_outlined),
        ),
      ],
    ),
    body: FutureBuilder(
      future: result,
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return CatalogError(onRetry: () => setState(() => result = _load()));
        }
        final (categories, products) = snapshot.requireData;
        final rootCategories = categories
            .where((item) => item.depth == 1)
            .toList();
        return ListView(
          padding: const EdgeInsets.all(20),
          children: [
            Text(
              'محصول را با مدرک بشناس.',
              style: Theme.of(
                context,
              ).textTheme.displaySmall?.copyWith(fontWeight: FontWeight.w900),
            ),
            const SizedBox(height: 8),
            const Text(
              'ترکیبات، ادعا، بازار و نسخه از قیمت و موجودی فروشنده جداست.',
            ),
            const SizedBox(height: 20),
            TextField(
              decoration: InputDecoration(
                prefixIcon: Icon(Icons.search),
                hintText: 'نام محصول، برند، INCI یا دسته…',
              ),
              textInputAction: TextInputAction.search,
              onSubmitted: (query) => context.go(
                '/search?q=${Uri.encodeQueryComponent(query.trim())}',
              ),
            ),
            const SizedBox(height: 20),
            SizedBox(
              height: 48,
              child: ListView.separated(
                scrollDirection: Axis.horizontal,
                itemCount: rootCategories.length,
                separatorBuilder: (_, _) => const SizedBox(width: 8),
                itemBuilder: (context, index) {
                  final item = rootCategories[index];
                  return ActionChip(
                    label: Text(item.name),
                    onPressed: () =>
                        context.go('/catalog/category/${item.slug}'),
                  );
                },
              ),
            ),
            const SizedBox(height: 24),
            if (products.isEmpty)
              const Card(
                child: Padding(
                  padding: EdgeInsets.all(24),
                  child: Text(
                    'هنوز محصول منتشرشده‌ای نیست؛ candidateها خودکار نمایش داده نمی‌شوند.',
                  ),
                ),
              )
            else
              LayoutBuilder(
                builder: (context, constraints) {
                  final columns = constraints.maxWidth >= 1000
                      ? 4
                      : constraints.maxWidth >= 650
                      ? 2
                      : 1;
                  return GridView.builder(
                    shrinkWrap: true,
                    physics: const NeverScrollableScrollPhysics(),
                    gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
                      crossAxisCount: columns,
                      childAspectRatio: 1.2,
                      crossAxisSpacing: 12,
                      mainAxisSpacing: 12,
                    ),
                    itemCount: products.length,
                    itemBuilder: (context, index) =>
                        ProductCard(product: products[index]),
                  );
                },
              ),
          ],
        );
      },
    ),
  );
}

class ProductCard extends StatelessWidget {
  const ProductCard({required this.product, this.onTap, super.key});
  final CatalogProduct product;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) => Card(
    clipBehavior: Clip.antiAlias,
    child: InkWell(
      onTap: onTap ?? () => context.go('/catalog/product/${product.slug}'),
      child: Padding(
        padding: const EdgeInsets.all(18),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(Icons.science_outlined, color: AppColors.primary),
            const Spacer(),
            Text(
              product.brand.name.isEmpty
                  ? product.brand.englishName
                  : product.brand.name,
              style: Theme.of(context).textTheme.labelMedium,
            ),
            const SizedBox(height: 6),
            Text(
              product.name,
              maxLines: 2,
              overflow: TextOverflow.ellipsis,
              style: Theme.of(
                context,
              ).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.w800),
            ),
            const SizedBox(height: 8),
            Text('نسخه ${product.revision} · ${product.coverage}'),
          ],
        ),
      ),
    ),
  );
}

class ProductDetailView extends StatefulWidget {
  const ProductDetailView({
    required this.repository,
    required this.slug,
    this.marketplaceRepository,
    this.commerceRepository,
    this.engagementRepository,
    super.key,
  });
  final CatalogRepository repository;
  final MarketplaceRepository? marketplaceRepository;
  final CommerceRepository? commerceRepository;
  final EngagementRepository? engagementRepository;
  final String slug;

  @override
  State<ProductDetailView> createState() => _ProductDetailViewState();
}

class _ProductDetailViewState extends State<ProductDetailView> {
  late Future<(CatalogProduct, ProductOffers)> result = _load();

  Future<(CatalogProduct, ProductOffers)> _load() async => (
    await widget.repository.product(widget.slug),
    await (widget.marketplaceRepository?.productOffers(widget.slug) ??
        Future.value(ProductOffers.empty)),
  );

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('شناسنامه محصول')),
    body: FutureBuilder(
      future: result,
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) {
          return CatalogError(onRetry: () => setState(() => result = _load()));
        }
        final (product, offers) = snapshot.requireData;
        return ListView(
          padding: const EdgeInsets.all(20),
          children: [
            if (product.recalls.isNotEmpty)
              Card(
                color: Theme.of(context).colorScheme.errorContainer,
                child: const ListTile(
                  leading: Icon(Icons.warning_amber_rounded),
                  title: Text('هشدار Recall فعال؛ عرضه باید متوقف باشد.'),
                ),
              ),
            Text(
              product.brand.name.isEmpty
                  ? product.brand.englishName
                  : product.brand.name,
              style: TextStyle(
                color: AppColors.primary,
                fontWeight: FontWeight.bold,
              ),
            ),
            Text(
              product.name,
              style: Theme.of(
                context,
              ).textTheme.displaySmall?.copyWith(fontWeight: FontWeight.w900),
            ),
            const SizedBox(height: 12),
            Text(product.description, style: const TextStyle(height: 1.8)),
            const SizedBox(height: 16),
            Wrap(
              spacing: 8,
              children: [
                Chip(label: Text('نسخه ${product.revision}')),
                Chip(label: Text(product.coverage)),
                Chip(label: Text(product.lifecycle)),
              ],
            ),
            FactSection(title: 'روش مصرف رسمی', value: product.usage),
            FactSection(title: 'هشدارها', value: product.warnings),
            OfferSection(
              offers: offers,
              onAdd: widget.commerceRepository == null
                  ? null
                  : (offerId) async {
                      await widget.commerceRepository!.addOffer(offerId);
                      if (!context.mounted) return;
                      ScaffoldMessenger.of(context).showSnackBar(
                        SnackBar(
                          content: const Text('آفر دقیق به سبد اضافه شد.'),
                          action: SnackBarAction(
                            label: 'مشاهده سبد',
                            onPressed: () => context.go('/cart'),
                          ),
                        ),
                      );
                    },
            ),
            FormulaSection(product: product),
            SkuSection(skus: product.skus),
            if (widget.engagementRepository != null)
              ProductEngagementSection(
                repository: widget.engagementRepository!,
                slug: widget.slug,
              ),
            SourceSection(sources: product.sources),
          ],
        );
      },
    ),
  );
}

class OfferSection extends StatelessWidget {
  const OfferSection({required this.offers, this.onAdd, super.key});
  final ProductOffers offers;
  final Future<void> Function(String offerId)? onAdd;

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 28),
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          'قیمت و موجودی فروشندگان',
          style: Theme.of(context).textTheme.titleLarge,
        ),
        const SizedBox(height: 6),
        const Text(
          'قیمت، موجودی، منبع و freshness مستقل از شناسنامه محصول کنترل می‌شوند.',
        ),
        const SizedBox(height: 12),
        if (offers.offers.isEmpty)
          const Card(
            child: ListTile(
              leading: Icon(Icons.inventory_2_outlined),
              title: Text('هنوز آفر تازه و معتبر ثبت نشده است.'),
            ),
          ),
        for (final offer in offers.offers)
          Card(
            color: offer.id == offers.selectedOfferId
                ? Theme.of(context).colorScheme.primaryContainer
                : null,
            child: ExpansionTile(
              leading: Icon(
                offer.purchaseable
                    ? Icons.verified_outlined
                    : Icons.block_outlined,
              ),
              title: Text(offer.sellerName),
              subtitle: Text(
                offer.price == null
                    ? 'قیمت معتبر در دسترس نیست'
                    : '${offer.price!.finalMinor} ${offer.price!.currency} · ${offer.available} موجود',
              ),
              trailing: offer.id == offers.selectedOfferId
                  ? const Chip(label: Text('منتخب'))
                  : null,
              children: [
                ListTile(
                  title: const Text('SLA ارسال'),
                  subtitle: Text('حداکثر ${offer.leadTimeHours} ساعت'),
                ),
                ListTile(
                  title: const Text('اصالت'),
                  subtitle: Text(offer.authenticityPolicy),
                ),
                ListTile(
                  title: const Text('بازگشت'),
                  subtitle: Text(offer.returnPolicy),
                ),
                ListTile(
                  title: const Text('چرا این پیشنهاد؟'),
                  subtitle: Text(offer.selectionExplanation),
                ),
                if (!offer.purchaseable)
                  ListTile(
                    textColor: Theme.of(context).colorScheme.error,
                    title: const Text('کنترل‌های مانع خرید'),
                    subtitle: Text(offer.unavailableReasons.join(' · ')),
                  ),
                Padding(
                  padding: const EdgeInsets.all(12),
                  child: FilledButton(
                    onPressed: offer.purchaseable && onAdd != null
                        ? () => onAdd!(offer.id)
                        : null,
                    child: const Text('افزودن این آفر به سبد'),
                  ),
                ),
              ],
            ),
          ),
      ],
    ),
  );
}

class BrandDetailView extends StatelessWidget {
  const BrandDetailView({
    required this.repository,
    required this.slug,
    super.key,
  });
  final CatalogRepository repository;
  final String slug;

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('برند')),
    body: FutureBuilder(
      future: repository.brand(slug),
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) return const CatalogError(onRetry: null);
        final value = snapshot.requireData;
        final products = (value['products'] as List<dynamic>? ?? const [])
            .whereType<Map<String, dynamic>>()
            .map(CatalogProduct.fromJson)
            .toList();
        return ListView(
          padding: const EdgeInsets.all(20),
          children: [
            Text(
              value['name_fa']?.toString().isNotEmpty == true
                  ? value['name_fa'].toString()
                  : value['name'].toString(),
              style: Theme.of(
                context,
              ).textTheme.displaySmall?.copyWith(fontWeight: FontWeight.w900),
            ),
            const SizedBox(height: 24),
            ...products.map((product) => ProductCard(product: product)),
          ],
        );
      },
    ),
  );
}

class FactSection extends StatelessWidget {
  const FactSection({required this.title, required this.value, super.key});
  final String title;
  final String value;
  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 28),
    child: Card(
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(title, style: Theme.of(context).textTheme.titleLarge),
            const SizedBox(height: 10),
            Text(
              value.isEmpty ? '—' : value,
              style: const TextStyle(height: 1.8),
            ),
          ],
        ),
      ),
    ),
  );
}

class FormulaSection extends StatelessWidget {
  const FormulaSection({required this.product, super.key});
  final CatalogProduct product;
  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 28),
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          'ترکیبات بر اساس بازار و نسخه',
          style: Theme.of(context).textTheme.titleLarge,
        ),
        const SizedBox(height: 8),
        Text(product.formulaNotice),
        for (final formula in product.formulas)
          Card(
            child: ExpansionTile(
              title: Text('نسخه ${formula['version']} · ${formula['market']}'),
              children: [
                for (final ingredient
                    in (formula['ingredients'] as List<dynamic>? ?? const [])
                        .whereType<Map<String, dynamic>>())
                  ListTile(
                    leading: Text(ingredient['position'].toString()),
                    title: Text(ingredient['inci'].toString()),
                    subtitle: Text(ingredient['name_fa']?.toString() ?? ''),
                  ),
              ],
            ),
          ),
      ],
    ),
  );
}

class SkuSection extends StatelessWidget {
  const SkuSection({required this.skus, super.key});
  final List<Map<String, dynamic>> skus;
  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 28),
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text('SKU و واریانت‌ها', style: Theme.of(context).textTheme.titleLarge),
        ...skus.map(
          (sku) => ListTile(
            leading: const Icon(Icons.palette_outlined),
            title: Text(sku['name'].toString()),
            subtitle: Text('${sku['code']} · ${sku['market']}'),
          ),
        ),
      ],
    ),
  );
}

class SourceSection extends StatelessWidget {
  const SourceSection({required this.sources, super.key});
  final List<Map<String, dynamic>> sources;
  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 28, bottom: 40),
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text('ردپای منابع', style: Theme.of(context).textTheme.titleLarge),
        ...sources.map(
          (source) => ListTile(
            leading: const Icon(Icons.verified_outlined),
            title: Text(
              source['publisher']?.toString() ?? source['name'].toString(),
            ),
            subtitle: Text(
              '${source['market'] ?? 'GLOBAL'} · ${source['locale'] ?? ''}',
            ),
          ),
        ),
      ],
    ),
  );
}

class CatalogError extends StatelessWidget {
  const CatalogError({required this.onRetry, super.key});
  final VoidCallback? onRetry;
  @override
  Widget build(BuildContext context) => Center(
    child: Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        const Icon(Icons.cloud_off_outlined, size: 48),
        const SizedBox(height: 12),
        const Text('داده کاتالوگ در دسترس نیست.'),
        if (onRetry != null)
          TextButton(onPressed: onRetry, child: const Text('تلاش دوباره')),
      ],
    ),
  );
}
