//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'synonym_rule_kind_enum.g.dart';

class SynonymRuleKindEnum extends EnumClass {

  /// * `equivalent` - Equivalent * `typo` - Typo * `transliteration` - Transliteration * `local_name` - Local name
  @BuiltValueEnumConst(wireName: r'equivalent')
  static const SynonymRuleKindEnum equivalent = _$equivalent;
  /// * `equivalent` - Equivalent * `typo` - Typo * `transliteration` - Transliteration * `local_name` - Local name
  @BuiltValueEnumConst(wireName: r'typo')
  static const SynonymRuleKindEnum typo = _$typo;
  /// * `equivalent` - Equivalent * `typo` - Typo * `transliteration` - Transliteration * `local_name` - Local name
  @BuiltValueEnumConst(wireName: r'transliteration')
  static const SynonymRuleKindEnum transliteration = _$transliteration;
  /// * `equivalent` - Equivalent * `typo` - Typo * `transliteration` - Transliteration * `local_name` - Local name
  @BuiltValueEnumConst(wireName: r'local_name')
  static const SynonymRuleKindEnum localName = _$localName;

  static Serializer<SynonymRuleKindEnum> get serializer => _$synonymRuleKindEnumSerializer;

  const SynonymRuleKindEnum._(String name): super(name);

  static BuiltSet<SynonymRuleKindEnum> get values => _$values;
  static SynonymRuleKindEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SynonymRuleKindEnumMixin = Object with _$SynonymRuleKindEnumMixin;
