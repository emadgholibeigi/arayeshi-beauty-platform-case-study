//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'client_type_enum.g.dart';

class ClientTypeEnum extends EnumClass {

  /// * `web` - web * `mobile` - mobile
  @BuiltValueEnumConst(wireName: r'web')
  static const ClientTypeEnum web = _$web;
  /// * `web` - web * `mobile` - mobile
  @BuiltValueEnumConst(wireName: r'mobile')
  static const ClientTypeEnum mobile = _$mobile;

  static Serializer<ClientTypeEnum> get serializer => _$clientTypeEnumSerializer;

  const ClientTypeEnum._(String name): super(name);

  static BuiltSet<ClientTypeEnum> get values => _$values;
  static ClientTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ClientTypeEnumMixin = Object with _$ClientTypeEnumMixin;
