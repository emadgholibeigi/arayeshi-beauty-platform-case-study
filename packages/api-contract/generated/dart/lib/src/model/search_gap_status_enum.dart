//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'search_gap_status_enum.g.dart';

class SearchGapStatusEnum extends EnumClass {

  /// * `open` - Open * `triaged` - Triaged * `resolved` - Resolved * `dismissed` - Dismissed
  @BuiltValueEnumConst(wireName: r'open')
  static const SearchGapStatusEnum open = _$open;
  /// * `open` - Open * `triaged` - Triaged * `resolved` - Resolved * `dismissed` - Dismissed
  @BuiltValueEnumConst(wireName: r'triaged')
  static const SearchGapStatusEnum triaged = _$triaged;
  /// * `open` - Open * `triaged` - Triaged * `resolved` - Resolved * `dismissed` - Dismissed
  @BuiltValueEnumConst(wireName: r'resolved')
  static const SearchGapStatusEnum resolved = _$resolved;
  /// * `open` - Open * `triaged` - Triaged * `resolved` - Resolved * `dismissed` - Dismissed
  @BuiltValueEnumConst(wireName: r'dismissed')
  static const SearchGapStatusEnum dismissed = _$dismissed;

  static Serializer<SearchGapStatusEnum> get serializer => _$searchGapStatusEnumSerializer;

  const SearchGapStatusEnum._(String name): super(name);

  static BuiltSet<SearchGapStatusEnum> get values => _$values;
  static SearchGapStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SearchGapStatusEnumMixin = Object with _$SearchGapStatusEnumMixin;
