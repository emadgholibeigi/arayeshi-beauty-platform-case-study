//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/ticket_message_input_kind_enum.dart';
import 'package:arayeshi_api/src/model/support_channel_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'ticket_message_input.g.dart';

/// TicketMessageInput
///
/// Properties:
/// * [body]
/// * [kind]
/// * [channel]
/// * [externalMessageId]
@BuiltValue()
abstract class TicketMessageInput implements Built<TicketMessageInput, TicketMessageInputBuilder> {
  @BuiltValueField(wireName: r'body')
  String get body;

  @BuiltValueField(wireName: r'kind')
  TicketMessageInputKindEnum? get kind;
  // enum kindEnum {  public,  internal,  };

  @BuiltValueField(wireName: r'channel')
  SupportChannelEnum? get channel;
  // enum channelEnum {  in_app,  chat,  email,  phone,  telegram,  };

  @BuiltValueField(wireName: r'external_message_id')
  String? get externalMessageId;

  TicketMessageInput._();

  factory TicketMessageInput([void updates(TicketMessageInputBuilder b)]) = _$TicketMessageInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(TicketMessageInputBuilder b) => b
      ..kind = TicketMessageInputKindEnum.public
      ..channel = SupportChannelEnum.inApp;

  @BuiltValueSerializer(custom: true)
  static Serializer<TicketMessageInput> get serializer => _$TicketMessageInputSerializer();
}

class _$TicketMessageInputSerializer implements PrimitiveSerializer<TicketMessageInput> {
  @override
  final Iterable<Type> types = const [TicketMessageInput, _$TicketMessageInput];

  @override
  final String wireName = r'TicketMessageInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    TicketMessageInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'body';
    yield serializers.serialize(
      object.body,
      specifiedType: const FullType(String),
    );
    if (object.kind != null) {
      yield r'kind';
      yield serializers.serialize(
        object.kind,
        specifiedType: const FullType(TicketMessageInputKindEnum),
      );
    }
    if (object.channel != null) {
      yield r'channel';
      yield serializers.serialize(
        object.channel,
        specifiedType: const FullType(SupportChannelEnum),
      );
    }
    if (object.externalMessageId != null) {
      yield r'external_message_id';
      yield serializers.serialize(
        object.externalMessageId,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    TicketMessageInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required TicketMessageInputBuilder result,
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
        case r'kind':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(TicketMessageInputKindEnum),
          ) as TicketMessageInputKindEnum?;
          if (valueDes == null) continue;
          result.kind = valueDes;
          break;
        case r'channel':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(SupportChannelEnum),
          ) as SupportChannelEnum?;
          if (valueDes == null) continue;
          result.channel = valueDes;
          break;
        case r'external_message_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.externalMessageId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  TicketMessageInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = TicketMessageInputBuilder();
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
