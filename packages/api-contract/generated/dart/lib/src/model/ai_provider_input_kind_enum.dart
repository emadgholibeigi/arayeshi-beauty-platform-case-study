//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'ai_provider_input_kind_enum.g.dart';

class AIProviderInputKindEnum extends EnumClass {

  /// * `openai` - openai * `deepseek` - deepseek * `self_hosted` - self_hosted * `sandbox` - sandbox
  @BuiltValueEnumConst(wireName: r'openai')
  static const AIProviderInputKindEnum openai = _$openai;
  /// * `openai` - openai * `deepseek` - deepseek * `self_hosted` - self_hosted * `sandbox` - sandbox
  @BuiltValueEnumConst(wireName: r'deepseek')
  static const AIProviderInputKindEnum deepseek = _$deepseek;
  /// * `openai` - openai * `deepseek` - deepseek * `self_hosted` - self_hosted * `sandbox` - sandbox
  @BuiltValueEnumConst(wireName: r'self_hosted')
  static const AIProviderInputKindEnum selfHosted = _$selfHosted;
  /// * `openai` - openai * `deepseek` - deepseek * `self_hosted` - self_hosted * `sandbox` - sandbox
  @BuiltValueEnumConst(wireName: r'sandbox')
  static const AIProviderInputKindEnum sandbox = _$sandbox;

  static Serializer<AIProviderInputKindEnum> get serializer => _$aIProviderInputKindEnumSerializer;

  const AIProviderInputKindEnum._(String name): super(name);

  static BuiltSet<AIProviderInputKindEnum> get values => _$values;
  static AIProviderInputKindEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class AIProviderInputKindEnumMixin = Object with _$AIProviderInputKindEnumMixin;
