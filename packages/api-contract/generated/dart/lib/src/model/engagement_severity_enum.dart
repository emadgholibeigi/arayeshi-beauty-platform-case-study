//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'engagement_severity_enum.g.dart';

class EngagementSeverityEnum extends EnumClass {

  /// * `low` - low * `normal` - normal * `high` - high * `critical` - critical
  @BuiltValueEnumConst(wireName: r'low')
  static const EngagementSeverityEnum low = _$low;
  /// * `low` - low * `normal` - normal * `high` - high * `critical` - critical
  @BuiltValueEnumConst(wireName: r'normal')
  static const EngagementSeverityEnum normal = _$normal;
  /// * `low` - low * `normal` - normal * `high` - high * `critical` - critical
  @BuiltValueEnumConst(wireName: r'high')
  static const EngagementSeverityEnum high = _$high;
  /// * `low` - low * `normal` - normal * `high` - high * `critical` - critical
  @BuiltValueEnumConst(wireName: r'critical')
  static const EngagementSeverityEnum critical = _$critical;

  static Serializer<EngagementSeverityEnum> get serializer => _$engagementSeverityEnumSerializer;

  const EngagementSeverityEnum._(String name): super(name);

  static BuiltSet<EngagementSeverityEnum> get values => _$values;
  static EngagementSeverityEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class EngagementSeverityEnumMixin = Object with _$EngagementSeverityEnumMixin;
