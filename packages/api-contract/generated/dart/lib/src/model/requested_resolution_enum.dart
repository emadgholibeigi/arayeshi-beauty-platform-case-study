//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'requested_resolution_enum.g.dart';

class RequestedResolutionEnum extends EnumClass {

  /// * `source_refund` - source_refund * `wallet_credit` - wallet_credit * `replacement` - replacement
  @BuiltValueEnumConst(wireName: r'source_refund')
  static const RequestedResolutionEnum sourceRefund = _$sourceRefund;
  /// * `source_refund` - source_refund * `wallet_credit` - wallet_credit * `replacement` - replacement
  @BuiltValueEnumConst(wireName: r'wallet_credit')
  static const RequestedResolutionEnum walletCredit = _$walletCredit;
  /// * `source_refund` - source_refund * `wallet_credit` - wallet_credit * `replacement` - replacement
  @BuiltValueEnumConst(wireName: r'replacement')
  static const RequestedResolutionEnum replacement = _$replacement;

  static Serializer<RequestedResolutionEnum> get serializer => _$requestedResolutionEnumSerializer;

  const RequestedResolutionEnum._(String name): super(name);

  static BuiltSet<RequestedResolutionEnum> get values => _$values;
  static RequestedResolutionEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class RequestedResolutionEnumMixin = Object with _$RequestedResolutionEnumMixin;
