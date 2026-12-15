//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'consultation_change_input_action_enum.g.dart';

class ConsultationChangeInputActionEnum extends EnumClass {

  /// * `reschedule` - reschedule * `cancel` - cancel
  @BuiltValueEnumConst(wireName: r'reschedule')
  static const ConsultationChangeInputActionEnum reschedule = _$reschedule;
  /// * `reschedule` - reschedule * `cancel` - cancel
  @BuiltValueEnumConst(wireName: r'cancel')
  static const ConsultationChangeInputActionEnum cancel = _$cancel;

  static Serializer<ConsultationChangeInputActionEnum> get serializer => _$consultationChangeInputActionEnumSerializer;

  const ConsultationChangeInputActionEnum._(String name): super(name);

  static BuiltSet<ConsultationChangeInputActionEnum> get values => _$values;
  static ConsultationChangeInputActionEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ConsultationChangeInputActionEnumMixin = Object with _$ConsultationChangeInputActionEnumMixin;
