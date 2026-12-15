//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'reason_code_enum.g.dart';

class ReasonCodeEnum extends EnumClass {

  /// * `abuse` - abuse * `pii` - pii * `advertising` - advertising * `medical_claim` - medical_claim * `illegal` - illegal * `fake` - fake
  @BuiltValueEnumConst(wireName: r'abuse')
  static const ReasonCodeEnum abuse = _$abuse;
  /// * `abuse` - abuse * `pii` - pii * `advertising` - advertising * `medical_claim` - medical_claim * `illegal` - illegal * `fake` - fake
  @BuiltValueEnumConst(wireName: r'pii')
  static const ReasonCodeEnum pii = _$pii;
  /// * `abuse` - abuse * `pii` - pii * `advertising` - advertising * `medical_claim` - medical_claim * `illegal` - illegal * `fake` - fake
  @BuiltValueEnumConst(wireName: r'advertising')
  static const ReasonCodeEnum advertising = _$advertising;
  /// * `abuse` - abuse * `pii` - pii * `advertising` - advertising * `medical_claim` - medical_claim * `illegal` - illegal * `fake` - fake
  @BuiltValueEnumConst(wireName: r'medical_claim')
  static const ReasonCodeEnum medicalClaim = _$medicalClaim;
  /// * `abuse` - abuse * `pii` - pii * `advertising` - advertising * `medical_claim` - medical_claim * `illegal` - illegal * `fake` - fake
  @BuiltValueEnumConst(wireName: r'illegal')
  static const ReasonCodeEnum illegal = _$illegal;
  /// * `abuse` - abuse * `pii` - pii * `advertising` - advertising * `medical_claim` - medical_claim * `illegal` - illegal * `fake` - fake
  @BuiltValueEnumConst(wireName: r'fake')
  static const ReasonCodeEnum fake = _$fake;

  static Serializer<ReasonCodeEnum> get serializer => _$reasonCodeEnumSerializer;

  const ReasonCodeEnum._(String name): super(name);

  static BuiltSet<ReasonCodeEnum> get values => _$values;
  static ReasonCodeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ReasonCodeEnumMixin = Object with _$ReasonCodeEnumMixin;
