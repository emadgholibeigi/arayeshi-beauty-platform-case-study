//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'search_gap_triage_severity_enum.g.dart';

class SearchGapTriageSeverityEnum extends EnumClass {

  /// * `low` - low * `medium` - medium * `high` - high * `critical` - critical
  @BuiltValueEnumConst(wireName: r'low')
  static const SearchGapTriageSeverityEnum low = _$low;
  /// * `low` - low * `medium` - medium * `high` - high * `critical` - critical
  @BuiltValueEnumConst(wireName: r'medium')
  static const SearchGapTriageSeverityEnum medium = _$medium;
  /// * `low` - low * `medium` - medium * `high` - high * `critical` - critical
  @BuiltValueEnumConst(wireName: r'high')
  static const SearchGapTriageSeverityEnum high = _$high;
  /// * `low` - low * `medium` - medium * `high` - high * `critical` - critical
  @BuiltValueEnumConst(wireName: r'critical')
  static const SearchGapTriageSeverityEnum critical = _$critical;

  static Serializer<SearchGapTriageSeverityEnum> get serializer => _$searchGapTriageSeverityEnumSerializer;

  const SearchGapTriageSeverityEnum._(String name): super(name);

  static BuiltSet<SearchGapTriageSeverityEnum> get values => _$values;
  static SearchGapTriageSeverityEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SearchGapTriageSeverityEnumMixin = Object with _$SearchGapTriageSeverityEnumMixin;
