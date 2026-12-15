//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'dart:core';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';
import 'package:one_of/one_of.dart';

part 'ai_provider_input_base_url.g.dart';

/// AIProviderInputBaseUrl
@BuiltValue()
abstract class AIProviderInputBaseUrl implements Built<AIProviderInputBaseUrl, AIProviderInputBaseUrlBuilder> {
  /// One Of [String]
  OneOf get oneOf;

  AIProviderInputBaseUrl._();

  factory AIProviderInputBaseUrl([void updates(AIProviderInputBaseUrlBuilder b)]) = _$AIProviderInputBaseUrl;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AIProviderInputBaseUrlBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AIProviderInputBaseUrl> get serializer => _$AIProviderInputBaseUrlSerializer();
}

class _$AIProviderInputBaseUrlSerializer implements PrimitiveSerializer<AIProviderInputBaseUrl> {
  @override
  final Iterable<Type> types = const [AIProviderInputBaseUrl, _$AIProviderInputBaseUrl];

  @override
  final String wireName = r'AIProviderInputBaseUrl';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AIProviderInputBaseUrl object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
  }

  @override
  Object serialize(
    Serializers serializers,
    AIProviderInputBaseUrl object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final oneOf = object.oneOf;
    return serializers.serialize(oneOf.value, specifiedType: FullType(oneOf.valueType))!;
  }

  @override
  AIProviderInputBaseUrl deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AIProviderInputBaseUrlBuilder();
    Object? oneOfDataSrc;
    final targetType = const FullType(OneOf, [FullType(String), FullType(String), ]);
    oneOfDataSrc = serialized;
    result.oneOf = serializers.deserialize(oneOfDataSrc, specifiedType: targetType) as OneOf;
    return result.build();
  }
}
