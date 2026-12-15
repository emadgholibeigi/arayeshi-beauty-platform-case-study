//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/locale_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'assistant_input.g.dart';

/// AssistantInput
///
/// Properties:
/// * [question]
/// * [conversationId]
/// * [locale]
/// * [memoryConsent]
@BuiltValue()
abstract class AssistantInput implements Built<AssistantInput, AssistantInputBuilder> {
  @BuiltValueField(wireName: r'question')
  String get question;

  @BuiltValueField(wireName: r'conversation_id')
  String? get conversationId;

  @BuiltValueField(wireName: r'locale')
  LocaleEnum? get locale;
  // enum localeEnum {  fa,  en,  };

  @BuiltValueField(wireName: r'memory_consent')
  bool? get memoryConsent;

  AssistantInput._();

  factory AssistantInput([void updates(AssistantInputBuilder b)]) = _$AssistantInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AssistantInputBuilder b) => b
      ..locale = LocaleEnum.fa
      ..memoryConsent = false;

  @BuiltValueSerializer(custom: true)
  static Serializer<AssistantInput> get serializer => _$AssistantInputSerializer();
}

class _$AssistantInputSerializer implements PrimitiveSerializer<AssistantInput> {
  @override
  final Iterable<Type> types = const [AssistantInput, _$AssistantInput];

  @override
  final String wireName = r'AssistantInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AssistantInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'question';
    yield serializers.serialize(
      object.question,
      specifiedType: const FullType(String),
    );
    if (object.conversationId != null) {
      yield r'conversation_id';
      yield serializers.serialize(
        object.conversationId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.locale != null) {
      yield r'locale';
      yield serializers.serialize(
        object.locale,
        specifiedType: const FullType(LocaleEnum),
      );
    }
    if (object.memoryConsent != null) {
      yield r'memory_consent';
      yield serializers.serialize(
        object.memoryConsent,
        specifiedType: const FullType(bool),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    AssistantInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AssistantInputBuilder result,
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
        case r'conversation_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.conversationId = valueDes;
          break;
        case r'locale':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(LocaleEnum),
          ) as LocaleEnum?;
          if (valueDes == null) continue;
          result.locale = valueDes;
          break;
        case r'memory_consent':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.memoryConsent = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AssistantInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AssistantInputBuilder();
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
