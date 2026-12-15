//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'ready_health_status_enum.g.dart';

class ReadyHealthStatusEnum extends EnumClass {

  /// * `ok` - ok * `error` - error
  @BuiltValueEnumConst(wireName: r'ok')
  static const ReadyHealthStatusEnum ok = _$ok;
  /// * `ok` - ok * `error` - error
  @BuiltValueEnumConst(wireName: r'error')
  static const ReadyHealthStatusEnum error = _$error;

  static Serializer<ReadyHealthStatusEnum> get serializer => _$readyHealthStatusEnumSerializer;

  const ReadyHealthStatusEnum._(String name): super(name);

  static BuiltSet<ReadyHealthStatusEnum> get values => _$values;
  static ReadyHealthStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ReadyHealthStatusEnumMixin = Object with _$ReadyHealthStatusEnumMixin;
