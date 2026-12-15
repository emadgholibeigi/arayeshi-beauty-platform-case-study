//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'ai_research_input.g.dart';

/// AIResearchInput
///
/// Properties:
/// * [question]
/// * [allowedDomains]
/// * [productId]
@BuiltValue()
abstract class AIResearchInput implements Built<AIResearchInput, AIResearchInputBuilder> {
  @BuiltValueField(wireName: r'question')
  String get question;

  @BuiltValueField(wireName: r'allowed_domains')
  BuiltList<String> get allowedDomains;

  @BuiltValueField(wireName: r'product_id')
  String? get productId;

  AIResearchInput._();

  factory AIResearchInput([void updates(AIResearchInputBuilder b)]) = _$AIResearchInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AIResearchInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AIResearchInput> get serializer => _$AIResearchInputSerializer();
}

class _$AIResearchInputSerializer implements PrimitiveSerializer<AIResearchInput> {
  @override
  final Iterable<Type> types = const [AIResearchInput, _$AIResearchInput];

  @override
  final String wireName = r'AIResearchInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AIResearchInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'question';
    yield serializers.serialize(
      object.question,
      specifiedType: const FullType(String),
    );
    yield r'allowed_domains';
    yield serializers.serialize(
      object.allowedDomains,
      specifiedType: const FullType(BuiltList, [FullType(String)]),
    );
    if (object.productId != null) {
      yield r'product_id';
      yield serializers.serialize(
        object.productId,
        specifiedType: const FullType.nullable(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    AIResearchInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AIResearchInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'question':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.question = valueDes;
          break;
        case r'allowed_domains':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(String)]),
          ) as BuiltList<String>;
          result.allowedDomains.replace(valueDes);
          break;
        case r'product_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.productId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AIResearchInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AIResearchInputBuilder();
    final serializedList = (serialized as Iterable<Object?>).toList();
    final unhandled = <Object?>[];
    _deserializeProperties(
      serializers,
      serialized,
      specifiedType: specifiedType,
      serializedList: serializedList,
      unhandled: unhandled,
      result: result,
    );
    return result.build();
  }
}
