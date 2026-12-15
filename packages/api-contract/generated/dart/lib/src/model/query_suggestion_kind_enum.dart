//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'query_suggestion_kind_enum.g.dart';

class QuerySuggestionKindEnum extends EnumClass {

  /// * `query` - Query * `campaign` - Campaign * `editorial` - Editorial
  @BuiltValueEnumConst(wireName: r'query')
  static const QuerySuggestionKindEnum query = _$query;
  /// * `query` - Query * `campaign` - Campaign * `editorial` - Editorial
  @BuiltValueEnumConst(wireName: r'campaign')
  static const QuerySuggestionKindEnum campaign = _$campaign;
  /// * `query` - Query * `campaign` - Campaign * `editorial` - Editorial
  @BuiltValueEnumConst(wireName: r'editorial')
  static const QuerySuggestionKindEnum editorial = _$editorial;

  static Serializer<QuerySuggestionKindEnum> get serializer => _$querySuggestionKindEnumSerializer;

  const QuerySuggestionKindEnum._(String name): super(name);

  static BuiltSet<QuerySuggestionKindEnum> get values => _$values;
  static QuerySuggestionKindEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class QuerySuggestionKindEnumMixin = Object with _$QuerySuggestionKindEnumMixin;
