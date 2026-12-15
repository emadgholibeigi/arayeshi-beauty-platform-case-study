//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'processing_mode_enum.g.dart';

class ProcessingModeEnum extends EnumClass {

  /// * `on_device` - on_device * `cloud` - cloud
  @BuiltValueEnumConst(wireName: r'on_device')
  static const ProcessingModeEnum onDevice = _$onDevice;
  /// * `on_device` - on_device * `cloud` - cloud
  @BuiltValueEnumConst(wireName: r'cloud')
  static const ProcessingModeEnum cloud = _$cloud;

  static Serializer<ProcessingModeEnum> get serializer => _$processingModeEnumSerializer;

  const ProcessingModeEnum._(String name): super(name);

  static BuiltSet<ProcessingModeEnum> get values => _$values;
  static ProcessingModeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ProcessingModeEnumMixin = Object with _$ProcessingModeEnumMixin;
