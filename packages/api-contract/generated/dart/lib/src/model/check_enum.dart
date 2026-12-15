//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'check_enum.g.dart';

class CheckEnum extends EnumClass {

  /// * `live` - live
  @BuiltValueEnumConst(wireName: r'live')
  static const CheckEnum live = _$live;

  static Serializer<CheckEnum> get serializer => _$checkEnumSerializer;

  const CheckEnum._(String name): super(name);

  static BuiltSet<CheckEnum> get values => _$values;
  static CheckEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class CheckEnumMixin = Object with _$CheckEnumMixin;
