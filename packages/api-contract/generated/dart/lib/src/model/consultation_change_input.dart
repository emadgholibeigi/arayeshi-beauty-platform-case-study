//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/consultation_change_input_action_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'consultation_change_input.g.dart';

/// ConsultationChangeInput
///
/// Properties:
/// * [action]
/// * [startsAt]
/// * [reason]
@BuiltValue()
abstract class ConsultationChangeInput implements Built<ConsultationChangeInput, ConsultationChangeInputBuilder> {
  @BuiltValueField(wireName: r'action')
  ConsultationChangeInputActionEnum get action;
  // enum actionEnum {  reschedule,  cancel,  };

  @BuiltValueField(wireName: r'starts_at')
  DateTime? get startsAt;

  @BuiltValueField(wireName: r'reason')
  String? get reason;

  ConsultationChangeInput._();

  factory ConsultationChangeInput([void updates(ConsultationChangeInputBuilder b)]) = _$ConsultationChangeInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ConsultationChangeInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ConsultationChangeInput> get serializer => _$ConsultationChangeInputSerializer();
}

class _$ConsultationChangeInputSerializer implements PrimitiveSerializer<ConsultationChangeInput> {
  @override
  final Iterable<Type> types = const [ConsultationChangeInput, _$ConsultationChangeInput];

  @override
  final String wireName = r'ConsultationChangeInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ConsultationChangeInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'action';
    yield serializers.serialize(
      object.action,
      specifiedType: const FullType(ConsultationChangeInputActionEnum),
    );
    if (object.startsAt != null) {
      yield r'starts_at';
      yield serializers.serialize(
        object.startsAt,
        specifiedType: const FullType(DateTime),
      );
    }
    if (object.reason != null) {
      yield r'reason';
      yield serializers.serialize(
        object.reason,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ConsultationChangeInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ConsultationChangeInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'action':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ConsultationChangeInputActionEnum),
          ) as ConsultationChangeInputActionEnum;
          result.action = valueDes;
          break;
        case r'starts_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.startsAt = valueDes;
          break;
        case r'reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.reason = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ConsultationChangeInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ConsultationChangeInputBuilder();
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
