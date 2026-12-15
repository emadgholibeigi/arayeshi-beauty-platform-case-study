//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'experience_input_kind_enum.g.dart';

class ExperienceInputKindEnum extends EnumClass {

  /// * `progress` - progress * `adverse_reaction` - adverse_reaction * `safety_concern` - safety_concern * `packaging_damage` - packaging_damage
  @BuiltValueEnumConst(wireName: r'progress')
  static const ExperienceInputKindEnum progress = _$progress;
  /// * `progress` - progress * `adverse_reaction` - adverse_reaction * `safety_concern` - safety_concern * `packaging_damage` - packaging_damage
  @BuiltValueEnumConst(wireName: r'adverse_reaction')
  static const ExperienceInputKindEnum adverseReaction = _$adverseReaction;
  /// * `progress` - progress * `adverse_reaction` - adverse_reaction * `safety_concern` - safety_concern * `packaging_damage` - packaging_damage
  @BuiltValueEnumConst(wireName: r'safety_concern')
  static const ExperienceInputKindEnum safetyConcern = _$safetyConcern;
  /// * `progress` - progress * `adverse_reaction` - adverse_reaction * `safety_concern` - safety_concern * `packaging_damage` - packaging_damage
  @BuiltValueEnumConst(wireName: r'packaging_damage')
  static const ExperienceInputKindEnum packagingDamage = _$packagingDamage;

  static Serializer<ExperienceInputKindEnum> get serializer => _$experienceInputKindEnumSerializer;

  const ExperienceInputKindEnum._(String name): super(name);

  static BuiltSet<ExperienceInputKindEnum> get values => _$values;
  static ExperienceInputKindEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ExperienceInputKindEnumMixin = Object with _$ExperienceInputKindEnumMixin;
