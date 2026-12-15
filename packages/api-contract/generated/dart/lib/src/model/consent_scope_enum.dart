//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'consent_scope_enum.g.dart';

class ConsentScopeEnum extends EnumClass {

  /// * `personalization` - personalization
  @BuiltValueEnumConst(wireName: r'personalization')
  static const ConsentScopeEnum personalization = _$personalization;

  static Serializer<ConsentScopeEnum> get serializer => _$consentScopeEnumSerializer;

  const ConsentScopeEnum._(String name): super(name);

  static BuiltSet<ConsentScopeEnum> get values => _$values;
  static ConsentScopeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ConsentScopeEnumMixin = Object with _$ConsentScopeEnumMixin;
