import 'dart:async';
import 'dart:io';

import 'package:arayeshi/core/theme/app_theme.dart';
import 'package:arayeshi/features/auth/domain/auth_session.dart';
import 'package:arayeshi/features/catalog/domain/catalog_models.dart';
import 'package:arayeshi/features/catalog/presentation/catalog_views.dart';
import 'package:arayeshi/features/discovery/data/discovery_repository.dart';
import 'package:arayeshi/features/discovery/domain/discovery_models.dart';
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:image_picker/image_picker.dart';
import 'package:mobile_scanner/mobile_scanner.dart';
import 'package:speech_to_text/speech_recognition_result.dart';
import 'package:speech_to_text/speech_to_text.dart';

class DiscoverySearchView extends StatefulWidget {
  const DiscoverySearchView({
    required this.repository,
    required this.session,
    this.initialQuery = '',
    super.key,
  });

  final DiscoveryRepository repository;
  final AuthSession session;
  final String initialQuery;

  @override
  State<DiscoverySearchView> createState() => _DiscoverySearchViewState();
}

class _DiscoverySearchViewState extends State<DiscoverySearchView> {
  late final TextEditingController queryController = TextEditingController(
    text: widget.initialQuery,
  );
  Future<ProductSearchPage>? result;
  List<SearchSuggestion> suggestions = const [];
  Timer? debounce;
  String sort = 'relevance';
  String? brand;
  String? category;
  int suggestionGeneration = 0;
  final Map<String, String> comparison = {};
  final Map<String, String> attributes = {};
  final TextEditingController ingredientInclude = TextEditingController();
  final TextEditingController ingredientExclude = TextEditingController();

  @override
  void initState() {
    super.initState();
    if (widget.initialQuery.trim().isNotEmpty) _search();
  }

  @override
  void dispose() {
    debounce?.cancel();
    queryController.dispose();
    ingredientInclude.dispose();
    ingredientExclude.dispose();
    super.dispose();
  }

  void _onQueryChanged(String value) {
    debounce?.cancel();
    final generation = ++suggestionGeneration;
    debounce = Timer(const Duration(milliseconds: 250), () async {
      try {
        final items = await widget.repository.autocomplete(value);
        if (mounted && generation == suggestionGeneration) {
          setState(() => suggestions = items);
        }
      } on Object {
        if (mounted && generation == suggestionGeneration) {
          setState(() => suggestions = const []);
        }
      }
    });
  }

  void _search({String? replacement}) {
    if (replacement != null) queryController.text = replacement;
    FocusManager.instance.primaryFocus?.unfocus();
    setState(() {
      suggestions = const [];
      result = widget.repository.search(
        query: queryController.text.trim(),
        category: category,
        brand: brand,
        sort: sort,
        attributes: attributes,
        ingredientInclude: ingredientInclude.text.trim(),
        ingredientExclude: ingredientExclude.text.trim(),
      );
    });
  }

  void _toggleCompare(CatalogProduct product) {
    setState(() {
      if (comparison.containsKey(product.slug)) {
        comparison.remove(product.slug);
        return;
      }
      if (comparison.length == 4) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('حداکثر چهار محصول قابل مقایسه است.')),
        );
        return;
      }
      if (comparison.isNotEmpty &&
          !comparison.containsValue(product.categorySlug)) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text(
              'مقایسه فقط بین محصولات یک دستهٔ نهایی انجام می‌شود.',
            ),
          ),
        );
        return;
      }
      comparison[product.slug] = product.categorySlug;
    });
  }

  bool _requireAccount() {
    if (widget.session.status == AuthStatus.signedIn &&
        widget.session.accessToken != null) {
      return true;
    }
    context.push('/login');
    return false;
  }

  void _message(String value) {
    if (mounted) {
      ScaffoldMessenger.of(
        context,
      ).showSnackBar(SnackBar(content: Text(value)));
    }
  }

  Future<void> _saveCurrentSearch() async {
    if (!_requireAccount()) return;
    final query = queryController.text.trim();
    if (query.isEmpty) {
      _message('ابتدا یک عبارت را جست‌وجو کنید.');
      return;
    }
    try {
      await widget.session.api.post('/me/saved-searches/', {
        'name': query,
        'query': query,
        'filters': {
          if (brand != null) 'brand': brand,
          if (category != null) 'category': category,
        },
        'alert_opt_in': false,
        'frequency': 'weekly',
        'cooldown_hours': 24,
      }, accessToken: widget.session.accessToken);
      _message('جست‌وجو ذخیره شد؛ اعلان به‌صورت پیش‌فرض خاموش است.');
    } on Object {
      _message('ذخیره جست‌وجو انجام نشد.');
    }
  }

  Future<void> _saveProduct(CatalogProduct product) async {
    if (!_requireAccount()) return;
    try {
      final raw =
          await widget.session.api.get(
                '/me/wishlists/',
                accessToken: widget.session.accessToken!,
              )
              as List<dynamic>;
      final wishlist = raw.isEmpty
          ? await widget.session.api.post('/me/wishlists/', {
              'name': 'علاقه‌مندی‌های من',
              'visibility': 'private',
            }, accessToken: widget.session.accessToken)
          : raw.first as Map<String, dynamic>;
      await widget.session.api.post(
        '/me/wishlists/${wishlist['id']}/items/',
        {'product': product.id},
        accessToken: widget.session.accessToken,
      );
      _message('محصول به فهرست خصوصی شما افزوده شد.');
    } on Object {
      _message('افزودن به علاقه‌مندی انجام نشد.');
    }
  }

  Future<void> _followProduct(CatalogProduct product) async {
    if (!_requireAccount()) return;
    try {
      await widget.session.api.post('/me/follows/', {
        'target_type': 'product',
        'target_id': product.id,
        'channel': 'in_app',
        'frequency': 'weekly',
        'active': true,
      }, accessToken: widget.session.accessToken);
      _message('دنبال‌کردن هفتگی محصول فعال شد.');
    } on Object {
      _message('این مورد قبلاً دنبال شده یا درخواست انجام نشد.');
    }
  }

  Future<void> _openProduct(CatalogProduct product) async {
    if (widget.session.status == AuthStatus.signedIn && product.id.isNotEmpty) {
      await widget.session.api
          .post('/me/recent-views/', {
            'product': product.id,
          }, accessToken: widget.session.accessToken)
          .catchError((_) => <String, dynamic>{});
    }
    if (mounted) context.push('/catalog/product/${product.slug}');
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(
      title: const Text('کشف محصول'),
      actions: [
        IconButton(
          tooltip: 'اسکن و شناسایی',
          onPressed: () => context.push('/discovery/capture'),
          icon: const Icon(Icons.document_scanner_outlined),
        ),
        IconButton(
          tooltip: 'راهنماها',
          onPressed: () => context.push('/magazine'),
          icon: const Icon(Icons.menu_book_outlined),
        ),
      ],
    ),
    floatingActionButton: comparison.length >= 2
        ? FloatingActionButton.extended(
            onPressed: () => context.push(
              '/discovery/compare?products=${Uri.encodeQueryComponent(comparison.keys.join(','))}',
            ),
            icon: const Icon(Icons.compare_arrows),
            label: Text('مقایسه ${comparison.length} محصول'),
          )
        : null,
    body: ListView(
      padding: const EdgeInsets.all(20),
      children: [
        Text(
          'دقیق جست‌وجو کن؛ منبع را ببین.',
          style: Theme.of(
            context,
          ).textTheme.headlineMedium?.copyWith(fontWeight: FontWeight.w900),
        ),
        const SizedBox(height: 16),
        SearchBar(
          controller: queryController,
          hintText: 'محصول، برند، INCI، بارکد یا دسته…',
          leading: const Icon(Icons.search),
          onChanged: _onQueryChanged,
          onSubmitted: (_) => _search(),
          trailing: [
            IconButton(
              tooltip: 'جست‌وجوی صوتی',
              onPressed: () async {
                final spoken = await showDialog<String>(
                  context: context,
                  builder: (_) => const VoiceSearchDialog(),
                );
                if (spoken != null && spoken.trim().isNotEmpty) {
                  _search(replacement: spoken);
                }
              },
              icon: const Icon(Icons.mic_none),
            ),
            IconButton(
              tooltip: 'جست‌وجو',
              onPressed: _search,
              icon: const Icon(Icons.arrow_back),
            ),
          ],
        ),
        if (suggestions.isNotEmpty)
          Card(
            margin: const EdgeInsets.only(top: 4),
            child: Column(
              children: suggestions
                  .map(
                    (item) => ListTile(
                      leading: Icon(_suggestionIcon(item.type)),
                      title: Text(item.text),
                      subtitle: Text(
                        '${_suggestionType(item.type)}${item.subtitle.isEmpty ? '' : ' · ${item.subtitle}'}',
                      ),
                      trailing: item.sponsored
                          ? const Chip(label: Text('تبلیغ'))
                          : null,
                      onTap: () {
                        if (item.type == 'product') {
                          context.push('/catalog/product/${item.id}');
                        } else {
                          _search(replacement: item.text);
                        }
                      },
                    ),
                  )
                  .toList(),
            ),
          ),
        const SizedBox(height: 14),
        Row(
          children: [
            Expanded(
              child: DropdownButtonFormField<String>(
                initialValue: sort,
                decoration: const InputDecoration(labelText: 'مرتب‌سازی'),
                items: const [
                  DropdownMenuItem(
                    value: 'relevance',
                    child: Text('مرتبط‌ترین'),
                  ),
                  DropdownMenuItem(value: 'newest', child: Text('جدیدترین')),
                  DropdownMenuItem(
                    value: 'popularity',
                    child: Text('محبوب‌ترین'),
                  ),
                  DropdownMenuItem(
                    value: 'rating',
                    child: Text('بالاترین امتیاز'),
                  ),
                ],
                onChanged: (value) {
                  if (value == null) return;
                  sort = value;
                  if (result != null) _search();
                },
              ),
            ),
            const SizedBox(width: 12),
            OutlinedButton.icon(
              onPressed: () => context.push('/discovery/capture'),
              icon: const Icon(Icons.qr_code_scanner),
              label: const Text('شناسایی'),
            ),
          ],
        ),
        Align(
          alignment: Alignment.centerRight,
          child: TextButton.icon(
            onPressed: _saveCurrentSearch,
            icon: const Icon(Icons.bookmark_add_outlined),
            label: const Text('ذخیره این جست‌وجو'),
          ),
        ),
        ExpansionTile(
          tilePadding: EdgeInsets.zero,
          title: const Text('فیلتر ترکیبات'),
          children: [
            TextField(
              controller: ingredientInclude,
              decoration: const InputDecoration(
                labelText: 'دارای ترکیب (نام رایج یا INCI)',
              ),
              onSubmitted: (_) => _search(),
            ),
            const SizedBox(height: 10),
            TextField(
              controller: ingredientExclude,
              decoration: const InputDecoration(labelText: 'فاقد ترکیب'),
              onSubmitted: (_) => _search(),
            ),
          ],
        ),
        const SizedBox(height: 18),
        if (result == null)
          const _SearchStart()
        else
          FutureBuilder<ProductSearchPage>(
            future: result,
            builder: (context, snapshot) {
              if (snapshot.connectionState != ConnectionState.done) {
                return const Center(
                  child: Padding(
                    padding: EdgeInsets.all(40),
                    child: CircularProgressIndicator(),
                  ),
                );
              }
              if (snapshot.hasError) {
                return CatalogError(onRetry: _search);
              }
              return _SearchResults(
                page: snapshot.requireData,
                selectedBrand: brand,
                selectedCategory: category,
                comparison: comparison,
                onBrand: (value) {
                  brand = value == brand ? null : value;
                  _search();
                },
                onCategory: (value) {
                  category = value == category ? null : value;
                  _search();
                },
                onCompare: _toggleCompare,
                onSave: _saveProduct,
                onFollow: _followProduct,
                onOpen: _openProduct,
                selectedAttributes: attributes,
                onAttribute: (code, value) {
                  if (attributes[code] == value) {
                    attributes.remove(code);
                  } else {
                    attributes[code] = value;
                  }
                  _search();
                },
              );
            },
          ),
      ],
    ),
  );
}

class _SearchStart extends StatelessWidget {
  const _SearchStart();

  @override
  Widget build(BuildContext context) => Card(
    child: Padding(
      padding: const EdgeInsets.all(24),
      child: Column(
        children: [
          Icon(Icons.travel_explore, size: 52, color: AppColors.primary),
          const SizedBox(height: 14),
          const Text(
            'فارسی، لاتین، نام محلی، ترکیبات و غلط‌های رایج پشتیبانی می‌شوند.',
            textAlign: TextAlign.center,
          ),
        ],
      ),
    ),
  );
}

class _SearchResults extends StatelessWidget {
  const _SearchResults({
    required this.page,
    required this.selectedBrand,
    required this.selectedCategory,
    required this.comparison,
    required this.onBrand,
    required this.onCategory,
    required this.onCompare,
    required this.onSave,
    required this.onFollow,
    required this.onOpen,
    required this.selectedAttributes,
    required this.onAttribute,
  });

  final ProductSearchPage page;
  final String? selectedBrand;
  final String? selectedCategory;
  final Map<String, String> comparison;
  final ValueChanged<String> onBrand;
  final ValueChanged<String> onCategory;
  final ValueChanged<CatalogProduct> onCompare;
  final ValueChanged<CatalogProduct> onSave;
  final ValueChanged<CatalogProduct> onFollow;
  final ValueChanged<CatalogProduct> onOpen;
  final Map<String, String> selectedAttributes;
  final void Function(String code, String value) onAttribute;

  @override
  Widget build(BuildContext context) => Column(
    crossAxisAlignment: CrossAxisAlignment.stretch,
    children: [
      Semantics(
        liveRegion: true,
        child: Text('${page.count} نتیجه · ${page.tookMs} میلی‌ثانیه'),
      ),
      if (page.degraded)
        const Card(
          color: Color(0xfffff3cd),
          child: ListTile(
            leading: Icon(Icons.cloud_off_outlined),
            title: Text(
              'جست‌وجوی پشتیبان فعال است؛ نتایج ممکن است محدودتر باشند.',
            ),
          ),
        ),
      if (page.correctedQuery case final corrected?)
        Text('نمایش نتایج برای «$corrected»'),
      _FacetChips(
        title: 'برند',
        values: page.facets['brand'] ?? const [],
        selected: selectedBrand,
        onSelected: onBrand,
      ),
      ...page.attributeFacets.map(
        (facet) => _FacetChips(
          title: facet.code,
          values: facet.values,
          selected: selectedAttributes[facet.code],
          onSelected: (value) => onAttribute(facet.code, value),
        ),
      ),
      _FacetChips(
        title: 'دسته',
        values: page.facets['category'] ?? const [],
        selected: selectedCategory,
        onSelected: onCategory,
      ),
      if (page.capabilities['price'] != true ||
          page.capabilities['inventory'] != true)
        const Padding(
          padding: EdgeInsets.symmetric(vertical: 10),
          child: Text(
            'قیمت و موجودی هنوز منبع قابل‌نمایش ندارند؛ اطلاعات ساختگی نمایش داده نمی‌شود.',
          ),
        ),
      if (page.products.isEmpty)
        Card(
          child: Padding(
            padding: const EdgeInsets.all(28),
            child: Column(
              children: [
                const Icon(Icons.search_off, size: 48),
                const SizedBox(height: 12),
                const Text('نتیجه‌ای پیدا نشد.'),
                TextButton.icon(
                  onPressed: () => context.push('/discovery/capture'),
                  icon: const Icon(Icons.add_circle_outline),
                  label: const Text('شناسایی یا ثبت ورودی دقیق‌تر'),
                ),
              ],
            ),
          ),
        )
      else
        ...page.products.map(
          (product) => Card(
            margin: const EdgeInsets.only(bottom: 12),
            child: Column(
              children: [
                SizedBox(
                  height: 210,
                  child: ProductCard(
                    product: product,
                    onTap: () => onOpen(product),
                  ),
                ),
                Wrap(
                  alignment: WrapAlignment.center,
                  children: [
                    TextButton.icon(
                      onPressed: () => onSave(product),
                      icon: const Icon(Icons.favorite_border),
                      label: const Text('علاقه‌مندی'),
                    ),
                    TextButton.icon(
                      onPressed: () => onFollow(product),
                      icon: const Icon(Icons.notifications_none),
                      label: const Text('دنبال‌کردن'),
                    ),
                  ],
                ),
                CheckboxListTile(
                  value: comparison.containsKey(product.slug),
                  onChanged: (_) => onCompare(product),
                  title: const Text('افزودن به مقایسه'),
                  controlAffinity: ListTileControlAffinity.leading,
                ),
              ],
            ),
          ),
        ),
      const SizedBox(height: 80),
    ],
  );
}

class _FacetChips extends StatelessWidget {
  const _FacetChips({
    required this.title,
    required this.values,
    required this.selected,
    required this.onSelected,
  });
  final String title;
  final List<FacetValue> values;
  final String? selected;
  final ValueChanged<String> onSelected;

  @override
  Widget build(BuildContext context) {
    if (values.isEmpty) return const SizedBox.shrink();
    return Padding(
      padding: const EdgeInsets.only(top: 14),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(title, style: Theme.of(context).textTheme.labelLarge),
          const SizedBox(height: 6),
          Wrap(
            spacing: 8,
            children: values
                .map(
                  (item) => FilterChip(
                    selected: selected == item.value,
                    label: Text('${item.value} (${item.count})'),
                    onSelected: (_) => onSelected(item.value),
                  ),
                )
                .toList(),
          ),
        ],
      ),
    );
  }
}

class ComparisonView extends StatelessWidget {
  const ComparisonView({
    required this.repository,
    required this.session,
    required this.slugs,
    super.key,
  });

  final DiscoveryRepository repository;
  final AuthSession session;
  final List<String> slugs;

  String _formatValue(dynamic value) {
    if (value == null || value == '') return '—';
    if (value is List) return value.map(_formatValue).join('، ');
    if (value is Map) {
      return value.entries
          .map((item) => '${item.key}: ${item.value}')
          .join('، ');
    }
    return value.toString();
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('مقایسه منبع‌دار')),
    body: slugs.length < 2 || slugs.length > 4
        ? const Center(child: Text('برای مقایسه دو تا چهار محصول انتخاب کنید.'))
        : FutureBuilder<ProductComparison>(
            future: repository.compare(slugs),
            builder: (context, snapshot) {
              if (snapshot.connectionState != ConnectionState.done) {
                return const Center(child: CircularProgressIndicator());
              }
              if (snapshot.hasError) return const CatalogError(onRetry: null);
              final data = snapshot.requireData;
              return ListView(
                padding: const EdgeInsets.all(20),
                children: [
                  Text(
                    'تفاوت‌ها در یک نگاه',
                    style: Theme.of(context).textTheme.headlineMedium,
                  ),
                  const SizedBox(height: 8),
                  Text(data.sourceNotice),
                  const SizedBox(height: 20),
                  SingleChildScrollView(
                    scrollDirection: Axis.horizontal,
                    child: DataTable(
                      columns: [
                        const DataColumn(label: Text('ویژگی')),
                        ...data.products.map(
                          (product) => DataColumn(label: Text(product.name)),
                        ),
                      ],
                      rows: data.rows
                          .map(
                            (row) => DataRow(
                              color: row.different
                                  ? WidgetStatePropertyAll(
                                      Theme.of(context)
                                          .colorScheme
                                          .primaryContainer
                                          .withValues(alpha: 0.35),
                                    )
                                  : null,
                              cells: [
                                DataCell(Text(row.code)),
                                ...row.values.map(
                                  (value) => DataCell(
                                    SizedBox(
                                      width: 190,
                                      child: Text(_formatValue(value)),
                                    ),
                                  ),
                                ),
                              ],
                            ),
                          )
                          .toList(),
                    ),
                  ),
                  const SizedBox(height: 18),
                  FilledButton.icon(
                    onPressed: session.status != AuthStatus.signedIn
                        ? () => context.push('/login')
                        : () async {
                            try {
                              await session.api.post(
                                '/me/comparisons/',
                                {
                                  'name': 'مقایسه ${data.products.first.name}',
                                  'products': slugs,
                                  'public': false,
                                },
                                accessToken: session.accessToken,
                              );
                              if (context.mounted) {
                                ScaffoldMessenger.of(context).showSnackBar(
                                  const SnackBar(
                                    content: Text(
                                      'مقایسه به‌صورت خصوصی ذخیره شد.',
                                    ),
                                  ),
                                );
                              }
                            } on Object {
                              if (context.mounted) {
                                ScaffoldMessenger.of(context).showSnackBar(
                                  const SnackBar(
                                    content: Text('ذخیره مقایسه انجام نشد.'),
                                  ),
                                );
                              }
                            }
                          },
                    icon: const Icon(Icons.save_outlined),
                    label: const Text('ذخیره مقایسه'),
                  ),
                ],
              );
            },
          ),
  );
}

class CaptureSearchView extends StatefulWidget {
  const CaptureSearchView({required this.repository, super.key});
  final DiscoveryRepository repository;

  @override
  State<CaptureSearchView> createState() => _CaptureSearchViewState();
}

class _CaptureSearchViewState extends State<CaptureSearchView> {
  final barcode = TextEditingController();
  final ocrText = TextEditingController();
  Future<IdentificationResult>? result;
  final ImagePicker imagePicker = ImagePicker();
  String? selectedImageName;

  bool get supportsCameraScanner => Platform.isAndroid || Platform.isIOS;

  @override
  void initState() {
    super.initState();
    _recoverLostImage();
  }

  Future<void> _recoverLostImage() async {
    if (!Platform.isAndroid) return;
    final lost = await imagePicker.retrieveLostData();
    if (lost.files?.isNotEmpty == true) await _identifyImage(lost.files!.first);
  }

  Future<void> _pickImage(ImageSource source) async {
    final image = await imagePicker.pickImage(
      source: source,
      requestFullMetadata: false,
    );
    if (image != null) await _identifyImage(image);
  }

  Future<void> _identifyImage(XFile image) async {
    final bytes = await image.readAsBytes();
    if (bytes.length > 5 * 1024 * 1024) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('حجم تصویر باید حداکثر ۵ مگابایت باشد.'),
          ),
        );
      }
      return;
    }
    final lower = image.name.toLowerCase();
    final contentType = lower.endsWith('.png')
        ? 'image/png'
        : lower.endsWith('.webp')
        ? 'image/webp'
        : 'image/jpeg';
    if (mounted) {
      setState(() {
        selectedImageName = image.name;
        result = widget.repository.visualIdentify(
          bytes: bytes,
          filename: image.name,
          contentType: contentType,
        );
      });
    }
  }

  @override
  void dispose() {
    barcode.dispose();
    ocrText.dispose();
    super.dispose();
  }

  void _identify() {
    if (barcode.text.trim().isEmpty && ocrText.text.trim().isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('بارکد یا متن روی بسته‌بندی را وارد کنید.'),
        ),
      );
      return;
    }
    setState(() {
      result = widget.repository.identify(
        barcode: barcode.text,
        ocrText: ocrText.text,
      );
    });
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('شناسایی محصول')),
    body: ListView(
      padding: const EdgeInsets.all(20),
      children: [
        const Text(
          'ورودی تصویر و بارکد فقط برای یافتن candidate استفاده می‌شود و متن خام در این مسیر ذخیره نمی‌شود.',
        ),
        const SizedBox(height: 18),
        if (supportsCameraScanner)
          FilledButton.icon(
            onPressed: () async {
              final value = await Navigator.of(context).push<String>(
                MaterialPageRoute(builder: (_) => const BarcodeCameraView()),
              );
              if (value != null) setState(() => barcode.text = value);
            },
            icon: const Icon(Icons.camera_alt_outlined),
            label: const Text('اسکن با دوربین'),
          )
        else
          const Card(
            child: ListTile(
              leading: Icon(Icons.desktop_windows_outlined),
              title: Text('اسکن دوربین روی Windows پشتیبانی نمی‌شود.'),
              subtitle: Text('کد را با اسکنر متصل یا صفحه‌کلید وارد کنید.'),
            ),
          ),
        const SizedBox(height: 12),
        Wrap(
          spacing: 10,
          runSpacing: 10,
          children: [
            OutlinedButton.icon(
              onPressed: () => _pickImage(ImageSource.gallery),
              icon: const Icon(Icons.image_search_outlined),
              label: const Text('تصویر بسته‌بندی'),
            ),
            if (supportsCameraScanner)
              OutlinedButton.icon(
                onPressed: () => _pickImage(ImageSource.camera),
                icon: const Icon(Icons.add_a_photo_outlined),
                label: const Text('گرفتن عکس محصول'),
              ),
          ],
        ),
        if (selectedImageName != null)
          Text('تصویر پردازش‌شده و ذخیره‌نشده: $selectedImageName'),
        const SizedBox(height: 12),
        TextField(
          controller: barcode,
          textDirection: TextDirection.ltr,
          decoration: const InputDecoration(
            labelText: 'GTIN / EAN / UPC / MPN / کد SKU',
            prefixIcon: Icon(Icons.qr_code_2),
          ),
        ),
        const SizedBox(height: 12),
        TextField(
          controller: ocrText,
          minLines: 3,
          maxLines: 6,
          decoration: const InputDecoration(
            labelText: 'متن تشخیص‌داده‌شده از بسته‌بندی',
            hintText: 'برند، نام محصول، واریانت، حجم…',
          ),
        ),
        const SizedBox(height: 16),
        FilledButton.icon(
          onPressed: _identify,
          icon: const Icon(Icons.manage_search),
          label: const Text('نمایش گزینه‌های احتمالی'),
        ),
        if (result != null)
          FutureBuilder<IdentificationResult>(
            future: result,
            builder: (context, snapshot) {
              if (snapshot.connectionState != ConnectionState.done) {
                return const Padding(
                  padding: EdgeInsets.all(32),
                  child: Center(child: CircularProgressIndicator()),
                );
              }
              if (snapshot.hasError) return const CatalogError(onRetry: null);
              final data = snapshot.requireData;
              return Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  const SizedBox(height: 20),
                  if (!data.persistedInput)
                    const Text(
                      'ورودی خام ذخیره نشد.',
                      style: TextStyle(color: AppColors.success),
                    ),
                  if (data.matches.isEmpty)
                    const Card(child: ListTile(title: Text('تطابقی پیدا نشد.')))
                  else
                    ...data.matches.map(
                      (match) => Card(
                        child: ListTile(
                          leading: const Icon(Icons.fact_check_outlined),
                          title: Text(
                            match.name.isEmpty ? match.slug : match.name,
                          ),
                          subtitle: Text('${match.brand} · ${match.reason}'),
                          onTap: match.slug.isEmpty
                              ? null
                              : () => context.push(
                                  '/catalog/product/${match.slug}',
                                ),
                        ),
                      ),
                    ),
                  const Text(
                    'نتیجهٔ شناسایی احتمال است؛ بسته‌بندی و واریانت را تطبیق دهید.',
                  ),
                ],
              );
            },
          ),
      ],
    ),
  );
}

class BarcodeCameraView extends StatefulWidget {
  const BarcodeCameraView({super.key});

  @override
  State<BarcodeCameraView> createState() => _BarcodeCameraViewState();
}

class _BarcodeCameraViewState extends State<BarcodeCameraView> {
  final MobileScannerController controller = MobileScannerController(
    formats: const [
      BarcodeFormat.ean13,
      BarcodeFormat.ean8,
      BarcodeFormat.upcA,
      BarcodeFormat.upcE,
      BarcodeFormat.code128,
      BarcodeFormat.dataMatrix,
    ],
  );
  bool handled = false;

  @override
  void dispose() {
    unawaited(controller.dispose());
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(
      title: const Text('بارکد را داخل کادر بگیرید'),
      actions: [
        IconButton(
          tooltip: 'چراغ',
          onPressed: controller.toggleTorch,
          icon: const Icon(Icons.flashlight_on_outlined),
        ),
      ],
    ),
    body: Stack(
      fit: StackFit.expand,
      children: [
        MobileScanner(
          controller: controller,
          onDetect: (capture) {
            if (handled || capture.barcodes.isEmpty) return;
            final value = capture.barcodes.first.rawValue;
            if (value == null || value.isEmpty) return;
            handled = true;
            controller.stop();
            Navigator.of(context).pop(value);
          },
        ),
        Center(
          child: Container(
            width: 300,
            height: 150,
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(20),
            ),
          ),
        ),
      ],
    ),
  );
}

class VoiceSearchDialog extends StatefulWidget {
  const VoiceSearchDialog({super.key});

  @override
  State<VoiceSearchDialog> createState() => _VoiceSearchDialogState();
}

class _VoiceSearchDialogState extends State<VoiceSearchDialog> {
  final SpeechToText speech = SpeechToText();
  final TextEditingController recognized = TextEditingController();
  bool ready = false;
  bool initializing = true;
  String? error;

  @override
  void initState() {
    super.initState();
    _initialize();
  }

  Future<void> _initialize() async {
    try {
      final available = await speech.initialize(
        onError: (value) {
          if (mounted) setState(() => error = value.errorMsg);
        },
        onStatus: (_) {
          if (mounted) setState(() {});
        },
      );
      if (mounted) {
        setState(() {
          ready = available;
          initializing = false;
          if (!available) error = 'تشخیص گفتار روی این دستگاه در دسترس نیست.';
        });
      }
    } on Object {
      if (mounted) {
        setState(() {
          initializing = false;
          error = 'مجوز یا سرویس تشخیص گفتار در دسترس نیست.';
        });
      }
    }
  }

  void _onResult(SpeechRecognitionResult value) {
    setState(() {
      recognized.text = value.recognizedWords;
      recognized.selection = TextSelection.collapsed(
        offset: recognized.text.length,
      );
    });
  }

  @override
  void dispose() {
    speech.cancel();
    recognized.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => AlertDialog(
    title: const Text('جست‌وجوی صوتی'),
    content: SizedBox(
      width: 430,
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          const Text(
            'عبارت کوتاه را بگویید؛ متن تا زمان تأیید جست‌وجو نمی‌شود.',
          ),
          const SizedBox(height: 14),
          TextField(
            controller: recognized,
            minLines: 2,
            maxLines: 4,
            onChanged: (_) => setState(() {}),
            decoration: const InputDecoration(labelText: 'متن قابل ویرایش'),
          ),
          const SizedBox(height: 12),
          if (initializing) const LinearProgressIndicator(),
          if (error != null)
            Text(
              error!,
              style: TextStyle(color: Theme.of(context).colorScheme.error),
            ),
          if (!initializing && ready)
            FilledButton.icon(
              onPressed: () async {
                if (speech.isListening) {
                  await speech.stop();
                } else {
                  await speech.listen(
                    onResult: _onResult,
                    listenOptions: SpeechListenOptions(
                      localeId: 'fa_IR',
                      listenFor: Duration(seconds: 20),
                      listenMode: ListenMode.search,
                    ),
                  );
                }
                if (mounted) setState(() {});
              },
              icon: Icon(speech.isListening ? Icons.stop : Icons.mic),
              label: Text(speech.isListening ? 'پایان ضبط' : 'شروع گفتار'),
            ),
        ],
      ),
    ),
    actions: [
      TextButton(
        onPressed: () => Navigator.pop(context),
        child: const Text('انصراف'),
      ),
      FilledButton(
        onPressed: recognized.text.trim().isEmpty
            ? null
            : () => Navigator.pop(context, recognized.text.trim()),
        child: const Text('تأیید و جست‌وجو'),
      ),
    ],
  );
}

class ContentListView extends StatelessWidget {
  const ContentListView({required this.repository, super.key});
  final DiscoveryRepository repository;

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('مجله و راهنما')),
    body: FutureBuilder<List<EditorialContent>>(
      future: repository.content(),
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) return const CatalogError(onRetry: null);
        return ListView(
          padding: const EdgeInsets.all(20),
          children: [
            Text(
              'محتوای کارشناسی، منبع‌دار و بازبینی‌شده',
              style: Theme.of(context).textTheme.headlineMedium,
            ),
            const SizedBox(height: 18),
            ...snapshot.requireData.map(
              (entry) => Card(
                child: ListTile(
                  leading: const Icon(Icons.auto_stories_outlined),
                  title: Text(entry.title),
                  subtitle: Text(
                    entry.excerpt,
                    maxLines: 2,
                    overflow: TextOverflow.ellipsis,
                  ),
                  trailing: Text(entry.kind),
                  onTap: () => context.push('/magazine/${entry.slug}'),
                ),
              ),
            ),
          ],
        );
      },
    ),
  );
}

class ContentDetailView extends StatelessWidget {
  const ContentDetailView({
    required this.repository,
    required this.slug,
    super.key,
  });
  final DiscoveryRepository repository;
  final String slug;

  @override
  Widget build(BuildContext context) => Scaffold(
    appBar: AppBar(title: const Text('راهنما')),
    body: FutureBuilder<EditorialContent>(
      future: repository.contentDetail(slug),
      builder: (context, snapshot) {
        if (snapshot.connectionState != ConnectionState.done) {
          return const Center(child: CircularProgressIndicator());
        }
        if (snapshot.hasError) return const CatalogError(onRetry: null);
        final entry = snapshot.requireData;
        return ListView(
          padding: const EdgeInsets.all(24),
          children: [
            Text(
              entry.title,
              style: Theme.of(
                context,
              ).textTheme.headlineLarge?.copyWith(fontWeight: FontWeight.w900),
            ),
            const SizedBox(height: 12),
            Text(entry.excerpt, style: Theme.of(context).textTheme.titleMedium),
            const SizedBox(height: 22),
            ...entry.body.map((block) => _ContentBlock(block: block)),
            const Divider(height: 40),
            Text('منبع: ${entry.sourceLabel} · بازبینی ${entry.revision}'),
          ],
        );
      },
    ),
  );
}

class _ContentBlock extends StatelessWidget {
  const _ContentBlock({required this.block});
  final Map<String, dynamic> block;

  @override
  Widget build(BuildContext context) {
    final type = block['type']?.toString();
    if (type == 'steps') {
      final items = block['items'] as List<dynamic>? ?? const [];
      return Card(
        child: Padding(
          padding: const EdgeInsets.all(18),
          child: Column(
            children: [
              for (var index = 0; index < items.length; index++)
                ListTile(
                  leading: CircleAvatar(child: Text('${index + 1}')),
                  title: Text(items[index].toString()),
                ),
            ],
          ),
        ),
      );
    }
    if (type == 'faq') {
      return ExpansionTile(
        title: Text(block['question']?.toString() ?? ''),
        children: [
          Padding(
            padding: const EdgeInsets.all(18),
            child: Text(block['answer']?.toString() ?? ''),
          ),
        ],
      );
    }
    final title = block['term']?.toString();
    final text = block['text']?.toString() ?? '';
    return Card(
      color: type == 'callout'
          ? Theme.of(context).colorScheme.secondaryContainer
          : null,
      child: Padding(
        padding: const EdgeInsets.all(18),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            if (title?.isNotEmpty == true) ...[
              Text(title!, style: Theme.of(context).textTheme.titleMedium),
              const SizedBox(height: 8),
            ],
            Text(text, style: const TextStyle(height: 1.8)),
          ],
        ),
      ),
    );
  }
}

IconData _suggestionIcon(String type) => switch (type) {
  'product' => Icons.science_outlined,
  'brand' => Icons.verified_outlined,
  'category' => Icons.category_outlined,
  _ => Icons.search,
};

String _suggestionType(String type) => switch (type) {
  'product' => 'محصول',
  'brand' => 'برند',
  'category' => 'دسته',
  _ => 'عبارت پیشنهادی',
};
