//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'question_input.g.dart';

/// QuestionInput
///
/// Properties:
/// * [body]
@BuiltValue()
abstract class QuestionInput implements Built<QuestionInput, QuestionInputBuilder> {
  @BuiltValueField(wireName: r'body')
  String get body;

  QuestionInput._();

  factory QuestionInput([void updates(QuestionInputBuilder b)]) = _$QuestionInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(QuestionInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<QuestionInput> get serializer => _$QuestionInputSerializer();
}

class _$QuestionInputSerializer implements PrimitiveSerializer<QuestionInput> {
  @override
  final Iterable<Type> types = const [QuestionInput, _$QuestionInput];

  @override
  final String wireName = r'QuestionInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    QuestionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'body';
    yield serializers.serialize(
      object.body,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    QuestionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required QuestionInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'body':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.body = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  QuestionInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = QuestionInputBuilder();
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
