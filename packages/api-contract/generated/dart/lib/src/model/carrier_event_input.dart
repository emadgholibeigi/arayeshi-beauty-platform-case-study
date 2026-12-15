//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/carrier_event_input_status_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'carrier_event_input.g.dart';

/// CarrierEventInput
///
/// Properties:
/// * [eventId]
/// * [trackingCode]
/// * [status]
/// * [occurredAt]
/// * [proof]
@BuiltValue()
abstract class CarrierEventInput implements Built<CarrierEventInput, CarrierEventInputBuilder> {
  @BuiltValueField(wireName: r'event_id')
  String get eventId;

  @BuiltValueField(wireName: r'tracking_code')
  String get trackingCode;

  @BuiltValueField(wireName: r'status')
  CarrierEventInputStatusEnum get status;
  // enum statusEnum {  label_created,  pickup_scheduled,  in_transit,  out_for_delivery,  delivered,  delivery_failed,  return_to_origin,  lost,  damaged,  };

  @BuiltValueField(wireName: r'occurred_at')
  DateTime get occurredAt;

  @BuiltValueField(wireName: r'proof')
  BuiltMap<String, JsonObject?>? get proof;

  CarrierEventInput._();

  factory CarrierEventInput([void updates(CarrierEventInputBuilder b)]) = _$CarrierEventInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CarrierEventInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CarrierEventInput> get serializer => _$CarrierEventInputSerializer();
}

class _$CarrierEventInputSerializer implements PrimitiveSerializer<CarrierEventInput> {
  @override
  final Iterable<Type> types = const [CarrierEventInput, _$CarrierEventInput];

  @override
  final String wireName = r'CarrierEventInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CarrierEventInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'event_id';
    yield serializers.serialize(
      object.eventId,
      specifiedType: const FullType(String),
    );
    yield r'tracking_code';
    yield serializers.serialize(
      object.trackingCode,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(CarrierEventInputStatusEnum),
    );
    yield r'occurred_at';
    yield serializers.serialize(
      object.occurredAt,
      specifiedType: const FullType(DateTime),
    );
    if (object.proof != null) {
      yield r'proof';
      yield serializers.serialize(
        object.proof,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    CarrierEventInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CarrierEventInputBuilder result,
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
        case r'tracking_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.trackingCode = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(CarrierEventInputStatusEnum),
          ) as CarrierEventInputStatusEnum;
          result.status = valueDes;
          break;
        case r'occurred_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.occurredAt = valueDes;
          break;
        case r'proof':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.proof.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CarrierEventInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CarrierEventInputBuilder();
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
