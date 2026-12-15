//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'synonym_rule_status_enum.g.dart';

class SynonymRuleStatusEnum extends EnumClass {

  /// * `draft` - Draft * `active` - Active * `suspended` - Suspended
  @BuiltValueEnumConst(wireName: r'draft')
  static const SynonymRuleStatusEnum draft = _$draft;
  /// * `draft` - Draft * `active` - Active * `suspended` - Suspended
  @BuiltValueEnumConst(wireName: r'active')
  static const SynonymRuleStatusEnum active = _$active;
  /// * `draft` - Draft * `active` - Active * `suspended` - Suspended
  @BuiltValueEnumConst(wireName: r'suspended')
  static const SynonymRuleStatusEnum suspended = _$suspended;

  static Serializer<SynonymRuleStatusEnum> get serializer => _$synonymRuleStatusEnumSerializer;

  const SynonymRuleStatusEnum._(String name): super(name);

  static BuiltSet<SynonymRuleStatusEnum> get values => _$values;
  static SynonymRuleStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SynonymRuleStatusEnumMixin = Object with _$SynonymRuleStatusEnumMixin;
