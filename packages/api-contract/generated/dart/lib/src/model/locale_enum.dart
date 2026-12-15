//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'locale_enum.g.dart';

class LocaleEnum extends EnumClass {

  /// * `fa` - fa * `en` - en
  @BuiltValueEnumConst(wireName: r'fa')
  static const LocaleEnum fa = _$fa;
  /// * `fa` - fa * `en` - en
  @BuiltValueEnumConst(wireName: r'en')
  static const LocaleEnum en = _$en;

  static Serializer<LocaleEnum> get serializer => _$localeEnumSerializer;

  const LocaleEnum._(String name): super(name);

  static BuiltSet<LocaleEnum> get values => _$values;
  static LocaleEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class LocaleEnumMixin = Object with _$LocaleEnumMixin;
