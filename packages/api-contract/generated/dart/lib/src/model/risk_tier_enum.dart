//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'risk_tier_enum.g.dart';

class RiskTierEnum extends EnumClass {

  /// * `low` - Low * `medium` - Medium * `high` - High * `critical` - Critical
  @BuiltValueEnumConst(wireName: r'low')
  static const RiskTierEnum low = _$low;
  /// * `low` - Low * `medium` - Medium * `high` - High * `critical` - Critical
  @BuiltValueEnumConst(wireName: r'medium')
  static const RiskTierEnum medium = _$medium;
  /// * `low` - Low * `medium` - Medium * `high` - High * `critical` - Critical
  @BuiltValueEnumConst(wireName: r'high')
  static const RiskTierEnum high = _$high;
  /// * `low` - Low * `medium` - Medium * `high` - High * `critical` - Critical
  @BuiltValueEnumConst(wireName: r'critical')
  static const RiskTierEnum critical = _$critical;

  static Serializer<RiskTierEnum> get serializer => _$riskTierEnumSerializer;

  const RiskTierEnum._(String name): super(name);

  static BuiltSet<RiskTierEnum> get values => _$values;
  static RiskTierEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class RiskTierEnumMixin = Object with _$RiskTierEnumMixin;
