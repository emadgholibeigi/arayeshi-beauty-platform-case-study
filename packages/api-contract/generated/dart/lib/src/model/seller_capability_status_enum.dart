//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_capability_status_enum.g.dart';

class SellerCapabilityStatusEnum extends EnumClass {

  /// * `pending` - Pending * `active` - Active * `suspended` - Suspended * `revoked` - Revoked
  @BuiltValueEnumConst(wireName: r'pending')
  static const SellerCapabilityStatusEnum pending = _$pending;
  /// * `pending` - Pending * `active` - Active * `suspended` - Suspended * `revoked` - Revoked
  @BuiltValueEnumConst(wireName: r'active')
  static const SellerCapabilityStatusEnum active = _$active;
  /// * `pending` - Pending * `active` - Active * `suspended` - Suspended * `revoked` - Revoked
  @BuiltValueEnumConst(wireName: r'suspended')
  static const SellerCapabilityStatusEnum suspended = _$suspended;
  /// * `pending` - Pending * `active` - Active * `suspended` - Suspended * `revoked` - Revoked
  @BuiltValueEnumConst(wireName: r'revoked')
  static const SellerCapabilityStatusEnum revoked = _$revoked;

  static Serializer<SellerCapabilityStatusEnum> get serializer => _$sellerCapabilityStatusEnumSerializer;

  const SellerCapabilityStatusEnum._(String name): super(name);

  static BuiltSet<SellerCapabilityStatusEnum> get values => _$values;
  static SellerCapabilityStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SellerCapabilityStatusEnumMixin = Object with _$SellerCapabilityStatusEnumMixin;
