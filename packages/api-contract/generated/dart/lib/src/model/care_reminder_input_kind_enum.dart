//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'care_reminder_input_kind_enum.g.dart';

class CareReminderInputKindEnum extends EnumClass {

  /// * `morning` - morning * `evening` - evening * `replenishment` - replenishment * `patch_test` - patch_test
  @BuiltValueEnumConst(wireName: r'morning')
  static const CareReminderInputKindEnum morning = _$morning;
  /// * `morning` - morning * `evening` - evening * `replenishment` - replenishment * `patch_test` - patch_test
  @BuiltValueEnumConst(wireName: r'evening')
  static const CareReminderInputKindEnum evening = _$evening;
  /// * `morning` - morning * `evening` - evening * `replenishment` - replenishment * `patch_test` - patch_test
  @BuiltValueEnumConst(wireName: r'replenishment')
  static const CareReminderInputKindEnum replenishment = _$replenishment;
  /// * `morning` - morning * `evening` - evening * `replenishment` - replenishment * `patch_test` - patch_test
  @BuiltValueEnumConst(wireName: r'patch_test')
  static const CareReminderInputKindEnum patchTest = _$patchTest;

  static Serializer<CareReminderInputKindEnum> get serializer => _$careReminderInputKindEnumSerializer;

  const CareReminderInputKindEnum._(String name): super(name);

  static BuiltSet<CareReminderInputKindEnum> get values => _$values;
  static CareReminderInputKindEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class CareReminderInputKindEnumMixin = Object with _$CareReminderInputKindEnumMixin;
