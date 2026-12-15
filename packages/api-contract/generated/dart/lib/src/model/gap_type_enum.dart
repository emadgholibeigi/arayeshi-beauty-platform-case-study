//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'gap_type_enum.g.dart';

class GapTypeEnum extends EnumClass {

  /// * `unclassified` - Unclassified * `synonym` - Synonym gap * `catalog` - Catalog gap * `sourcing` - Sourcing candidate * `invalid` - Invalid or unsafe query
  @BuiltValueEnumConst(wireName: r'unclassified')
  static const GapTypeEnum unclassified = _$unclassified;
  /// * `unclassified` - Unclassified * `synonym` - Synonym gap * `catalog` - Catalog gap * `sourcing` - Sourcing candidate * `invalid` - Invalid or unsafe query
  @BuiltValueEnumConst(wireName: r'synonym')
  static const GapTypeEnum synonym = _$synonym;
  /// * `unclassified` - Unclassified * `synonym` - Synonym gap * `catalog` - Catalog gap * `sourcing` - Sourcing candidate * `invalid` - Invalid or unsafe query
  @BuiltValueEnumConst(wireName: r'catalog')
  static const GapTypeEnum catalog = _$catalog;
  /// * `unclassified` - Unclassified * `synonym` - Synonym gap * `catalog` - Catalog gap * `sourcing` - Sourcing candidate * `invalid` - Invalid or unsafe query
  @BuiltValueEnumConst(wireName: r'sourcing')
  static const GapTypeEnum sourcing = _$sourcing;
  /// * `unclassified` - Unclassified * `synonym` - Synonym gap * `catalog` - Catalog gap * `sourcing` - Sourcing candidate * `invalid` - Invalid or unsafe query
  @BuiltValueEnumConst(wireName: r'invalid')
  static const GapTypeEnum invalid = _$invalid;

  static Serializer<GapTypeEnum> get serializer => _$gapTypeEnumSerializer;

  const GapTypeEnum._(String name): super(name);

  static BuiltSet<GapTypeEnum> get values => _$values;
  static GapTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class GapTypeEnumMixin = Object with _$GapTypeEnumMixin;
