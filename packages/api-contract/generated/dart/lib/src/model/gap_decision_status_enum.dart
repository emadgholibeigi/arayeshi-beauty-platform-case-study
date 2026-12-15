//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'gap_decision_status_enum.g.dart';

class GapDecisionStatusEnum extends EnumClass {

  /// * `triaged` - triaged * `resolved` - resolved * `rejected` - rejected
  @BuiltValueEnumConst(wireName: r'triaged')
  static const GapDecisionStatusEnum triaged = _$triaged;
  /// * `triaged` - triaged * `resolved` - resolved * `rejected` - rejected
  @BuiltValueEnumConst(wireName: r'resolved')
  static const GapDecisionStatusEnum resolved = _$resolved;
  /// * `triaged` - triaged * `resolved` - resolved * `rejected` - rejected
  @BuiltValueEnumConst(wireName: r'rejected')
  static const GapDecisionStatusEnum rejected = _$rejected;

  static Serializer<GapDecisionStatusEnum> get serializer => _$gapDecisionStatusEnumSerializer;

  const GapDecisionStatusEnum._(String name): super(name);

  static BuiltSet<GapDecisionStatusEnum> get values => _$values;
  static GapDecisionStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class GapDecisionStatusEnumMixin = Object with _$GapDecisionStatusEnumMixin;
