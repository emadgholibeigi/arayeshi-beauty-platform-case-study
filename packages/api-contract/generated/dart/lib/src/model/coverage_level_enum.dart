//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'coverage_level_enum.g.dart';

class CoverageLevelEnum extends EnumClass {

  /// * `D0` - Discovered * `D1` - Identity verified * `D2` - Enumerated * `D3` - Publishable * `D4` - Commerce ready * `D5` - Continuously monitored
  @BuiltValueEnumConst(wireName: r'D0')
  static const CoverageLevelEnum D0 = _$D0;
  /// * `D0` - Discovered * `D1` - Identity verified * `D2` - Enumerated * `D3` - Publishable * `D4` - Commerce ready * `D5` - Continuously monitored
  @BuiltValueEnumConst(wireName: r'D1')
  static const CoverageLevelEnum D1 = _$D1;
  /// * `D0` - Discovered * `D1` - Identity verified * `D2` - Enumerated * `D3` - Publishable * `D4` - Commerce ready * `D5` - Continuously monitored
  @BuiltValueEnumConst(wireName: r'D2')
  static const CoverageLevelEnum D2 = _$D2;
  /// * `D0` - Discovered * `D1` - Identity verified * `D2` - Enumerated * `D3` - Publishable * `D4` - Commerce ready * `D5` - Continuously monitored
  @BuiltValueEnumConst(wireName: r'D3')
  static const CoverageLevelEnum D3 = _$D3;
  /// * `D0` - Discovered * `D1` - Identity verified * `D2` - Enumerated * `D3` - Publishable * `D4` - Commerce ready * `D5` - Continuously monitored
  @BuiltValueEnumConst(wireName: r'D4')
  static const CoverageLevelEnum D4 = _$D4;
  /// * `D0` - Discovered * `D1` - Identity verified * `D2` - Enumerated * `D3` - Publishable * `D4` - Commerce ready * `D5` - Continuously monitored
  @BuiltValueEnumConst(wireName: r'D5')
  static const CoverageLevelEnum D5 = _$D5;

  static Serializer<CoverageLevelEnum> get serializer => _$coverageLevelEnumSerializer;

  const CoverageLevelEnum._(String name): super(name);

  static BuiltSet<CoverageLevelEnum> get values => _$values;
  static CoverageLevelEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class CoverageLevelEnumMixin = Object with _$CoverageLevelEnumMixin;
