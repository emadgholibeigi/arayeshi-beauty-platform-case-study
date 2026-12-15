//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_feed_status_enum.g.dart';

class SellerFeedStatusEnum extends EnumClass {

  /// * `draft` - Draft * `active` - Active * `degraded` - Degraded * `paused` - Paused
  @BuiltValueEnumConst(wireName: r'draft')
  static const SellerFeedStatusEnum draft = _$draft;
  /// * `draft` - Draft * `active` - Active * `degraded` - Degraded * `paused` - Paused
  @BuiltValueEnumConst(wireName: r'active')
  static const SellerFeedStatusEnum active = _$active;
  /// * `draft` - Draft * `active` - Active * `degraded` - Degraded * `paused` - Paused
  @BuiltValueEnumConst(wireName: r'degraded')
  static const SellerFeedStatusEnum degraded = _$degraded;
  /// * `draft` - Draft * `active` - Active * `degraded` - Degraded * `paused` - Paused
  @BuiltValueEnumConst(wireName: r'paused')
  static const SellerFeedStatusEnum paused = _$paused;

  static Serializer<SellerFeedStatusEnum> get serializer => _$sellerFeedStatusEnumSerializer;

  const SellerFeedStatusEnum._(String name): super(name);

  static BuiltSet<SellerFeedStatusEnum> get values => _$values;
  static SellerFeedStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SellerFeedStatusEnumMixin = Object with _$SellerFeedStatusEnumMixin;
