//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/moderation_input_action_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'moderation_input.g.dart';

/// ModerationInput
///
/// Properties:
/// * [action]
/// * [reasonCodes]
/// * [note]
@BuiltValue()
abstract class ModerationInput implements Built<ModerationInput, ModerationInputBuilder> {
  @BuiltValueField(wireName: r'action')
  ModerationInputActionEnum get action;
  // enum actionEnum {  publish,  reject,  hide,  restore,  };

  @BuiltValueField(wireName: r'reason_codes')
  BuiltList<String> get reasonCodes;

  @BuiltValueField(wireName: r'note')
  String get note;

  ModerationInput._();

  factory ModerationInput([void updates(ModerationInputBuilder b)]) = _$ModerationInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ModerationInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ModerationInput> get serializer => _$ModerationInputSerializer();
}

class _$ModerationInputSerializer implements PrimitiveSerializer<ModerationInput> {
  @override
  final Iterable<Type> types = const [ModerationInput, _$ModerationInput];

  @override
  final String wireName = r'ModerationInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ModerationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'action';
    yield serializers.serialize(
      object.action,
      specifiedType: const FullType(ModerationInputActionEnum),
    );
    yield r'reason_codes';
    yield serializers.serialize(
      object.reasonCodes,
      specifiedType: const FullType(BuiltList, [FullType(String)]),
    );
    yield r'note';
    yield serializers.serialize(
      object.note,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ModerationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ModerationInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'action':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ModerationInputActionEnum),
          ) as ModerationInputActionEnum;
          result.action = valueDes;
          break;
        case r'reason_codes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(String)]),
          ) as BuiltList<String>;
          result.reasonCodes.replace(valueDes);
          break;
        case r'note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.note = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ModerationInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ModerationInputBuilder();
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
