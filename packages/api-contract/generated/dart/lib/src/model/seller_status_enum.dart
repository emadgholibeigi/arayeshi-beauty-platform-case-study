//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_status_enum.g.dart';

class SellerStatusEnum extends EnumClass {

  /// * `approved` - Approved * `suspended` - Suspended * `revalidation_due` - Revalidation due * `terminated` - Terminated
  @BuiltValueEnumConst(wireName: r'approved')
  static const SellerStatusEnum approved = _$approved;
  /// * `approved` - Approved * `suspended` - Suspended * `revalidation_due` - Revalidation due * `terminated` - Terminated
  @BuiltValueEnumConst(wireName: r'suspended')
  static const SellerStatusEnum suspended = _$suspended;
  /// * `approved` - Approved * `suspended` - Suspended * `revalidation_due` - Revalidation due * `terminated` - Terminated
  @BuiltValueEnumConst(wireName: r'revalidation_due')
  static const SellerStatusEnum revalidationDue = _$revalidationDue;
  /// * `approved` - Approved * `suspended` - Suspended * `revalidation_due` - Revalidation due * `terminated` - Terminated
  @BuiltValueEnumConst(wireName: r'terminated')
  static const SellerStatusEnum terminated = _$terminated;

  static Serializer<SellerStatusEnum> get serializer => _$sellerStatusEnumSerializer;

  const SellerStatusEnum._(String name): super(name);

  static BuiltSet<SellerStatusEnum> get values => _$values;
  static SellerStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SellerStatusEnumMixin = Object with _$SellerStatusEnumMixin;
