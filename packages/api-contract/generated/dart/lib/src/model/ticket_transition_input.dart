//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/to_state_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'ticket_transition_input.g.dart';

/// TicketTransitionInput
///
/// Properties:
/// * [toState]
/// * [reasonCode]
/// * [publicNote]
/// * [internalNote]
@BuiltValue()
abstract class TicketTransitionInput implements Built<TicketTransitionInput, TicketTransitionInputBuilder> {
  @BuiltValueField(wireName: r'to_state')
  ToStateEnum get toState;
  // enum toStateEnum {  open,  pending_customer,  pending_seller,  pending_internal,  escalated,  resolved,  closed,  reopened,  };

  @BuiltValueField(wireName: r'reason_code')
  String get reasonCode;

  @BuiltValueField(wireName: r'public_note')
  String? get publicNote;

  @BuiltValueField(wireName: r'internal_note')
  String? get internalNote;

  TicketTransitionInput._();

  factory TicketTransitionInput([void updates(TicketTransitionInputBuilder b)]) = _$TicketTransitionInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(TicketTransitionInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<TicketTransitionInput> get serializer => _$TicketTransitionInputSerializer();
}

class _$TicketTransitionInputSerializer implements PrimitiveSerializer<TicketTransitionInput> {
  @override
  final Iterable<Type> types = const [TicketTransitionInput, _$TicketTransitionInput];

  @override
  final String wireName = r'TicketTransitionInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    TicketTransitionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'to_state';
    yield serializers.serialize(
      object.toState,
      specifiedType: const FullType(ToStateEnum),
    );
    yield r'reason_code';
    yield serializers.serialize(
      object.reasonCode,
      specifiedType: const FullType(String),
    );
    if (object.publicNote != null) {
      yield r'public_note';
      yield serializers.serialize(
        object.publicNote,
        specifiedType: const FullType(String),
      );
    }
    if (object.internalNote != null) {
      yield r'internal_note';
      yield serializers.serialize(
        object.internalNote,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    TicketTransitionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required TicketTransitionInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'to_state':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ToStateEnum),
          ) as ToStateEnum;
          result.toState = valueDes;
          break;
        case r'reason_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reasonCode = valueDes;
          break;
        case r'public_note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.publicNote = valueDes;
          break;
        case r'internal_note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.internalNote = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  TicketTransitionInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = TicketTransitionInputBuilder();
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
