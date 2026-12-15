//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'surface_enum.g.dart';

class SurfaceEnum extends EnumClass {

  /// * `storefront` - storefront * `android` - android * `ios` - ios * `windows` - windows
  @BuiltValueEnumConst(wireName: r'storefront')
  static const SurfaceEnum storefront = _$storefront;
  /// * `storefront` - storefront * `android` - android * `ios` - ios * `windows` - windows
  @BuiltValueEnumConst(wireName: r'android')
  static const SurfaceEnum android = _$android;
  /// * `storefront` - storefront * `android` - android * `ios` - ios * `windows` - windows
  @BuiltValueEnumConst(wireName: r'ios')
  static const SurfaceEnum ios = _$ios;
  /// * `storefront` - storefront * `android` - android * `ios` - ios * `windows` - windows
  @BuiltValueEnumConst(wireName: r'windows')
  static const SurfaceEnum windows = _$windows;

  static Serializer<SurfaceEnum> get serializer => _$surfaceEnumSerializer;

  const SurfaceEnum._(String name): super(name);

  static BuiltSet<SurfaceEnum> get values => _$values;
  static SurfaceEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SurfaceEnumMixin = Object with _$SurfaceEnumMixin;
