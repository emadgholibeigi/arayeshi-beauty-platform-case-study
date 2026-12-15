//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/payment_output.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'webhook_output.g.dart';

/// WebhookOutput
///
/// Properties:
/// * [eventId]
/// * [status]
/// * [duplicate]
/// * [payment]
@BuiltValue()
abstract class WebhookOutput implements Built<WebhookOutput, WebhookOutputBuilder> {
  @BuiltValueField(wireName: r'event_id')
  String get eventId;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'duplicate')
  bool get duplicate;

  @BuiltValueField(wireName: r'payment')
  PaymentOutput? get payment;

  WebhookOutput._();

  factory WebhookOutput([void updates(WebhookOutputBuilder b)]) = _$WebhookOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(WebhookOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<WebhookOutput> get serializer => _$WebhookOutputSerializer();
}

class _$WebhookOutputSerializer implements PrimitiveSerializer<WebhookOutput> {
  @override
  final Iterable<Type> types = const [WebhookOutput, _$WebhookOutput];

  @override
  final String wireName = r'WebhookOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    WebhookOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'event_id';
    yield serializers.serialize(
      object.eventId,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'duplicate';
    yield serializers.serialize(
      object.duplicate,
      specifiedType: const FullType(bool),
    );
    yield r'payment';
    yield object.payment == null ? null : serializers.serialize(
      object.payment,
      specifiedType: const FullType.nullable(PaymentOutput),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    WebhookOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required WebhookOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'event_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.eventId = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'duplicate':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.duplicate = valueDes;
          break;
        case r'payment':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(PaymentOutput),
          ) as PaymentOutput?;
          if (valueDes == null) continue;
          result.payment.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  WebhookOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = WebhookOutputBuilder();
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
