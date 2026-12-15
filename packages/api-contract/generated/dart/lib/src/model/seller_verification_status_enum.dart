//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_verification_status_enum.g.dart';

class SellerVerificationStatusEnum extends EnumClass {

  /// * `pending` - Pending * `verified` - Verified * `rejected` - Rejected * `expired` - Expired
  @BuiltValueEnumConst(wireName: r'pending')
  static const SellerVerificationStatusEnum pending = _$pending;
  /// * `pending` - Pending * `verified` - Verified * `rejected` - Rejected * `expired` - Expired
  @BuiltValueEnumConst(wireName: r'verified')
  static const SellerVerificationStatusEnum verified = _$verified;
  /// * `pending` - Pending * `verified` - Verified * `rejected` - Rejected * `expired` - Expired
  @BuiltValueEnumConst(wireName: r'rejected')
  static const SellerVerificationStatusEnum rejected = _$rejected;
  /// * `pending` - Pending * `verified` - Verified * `rejected` - Rejected * `expired` - Expired
  @BuiltValueEnumConst(wireName: r'expired')
  static const SellerVerificationStatusEnum expired = _$expired;

  static Serializer<SellerVerificationStatusEnum> get serializer => _$sellerVerificationStatusEnumSerializer;

  const SellerVerificationStatusEnum._(String name): super(name);

  static BuiltSet<SellerVerificationStatusEnum> get values => _$values;
  static SellerVerificationStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SellerVerificationStatusEnumMixin = Object with _$SellerVerificationStatusEnumMixin;
