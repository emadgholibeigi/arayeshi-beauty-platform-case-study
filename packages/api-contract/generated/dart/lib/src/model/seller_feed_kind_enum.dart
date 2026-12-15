//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_feed_kind_enum.g.dart';

class SellerFeedKindEnum extends EnumClass {

  /// * `csv` - CSV * `api` - API * `webhook` - Webhook
  @BuiltValueEnumConst(wireName: r'csv')
  static const SellerFeedKindEnum csv = _$csv;
  /// * `csv` - CSV * `api` - API * `webhook` - Webhook
  @BuiltValueEnumConst(wireName: r'api')
  static const SellerFeedKindEnum api = _$api;
  /// * `csv` - CSV * `api` - API * `webhook` - Webhook
  @BuiltValueEnumConst(wireName: r'webhook')
  static const SellerFeedKindEnum webhook = _$webhook;

  static Serializer<SellerFeedKindEnum> get serializer => _$sellerFeedKindEnumSerializer;

  const SellerFeedKindEnum._(String name): super(name);

  static BuiltSet<SellerFeedKindEnum> get values => _$values;
  static SellerFeedKindEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SellerFeedKindEnumMixin = Object with _$SellerFeedKindEnumMixin;
