//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'shipment_input.g.dart';

/// ShipmentInput
///
/// Properties:
/// * [carrierCode]
/// * [trackingCode]
@BuiltValue()
abstract class ShipmentInput implements Built<ShipmentInput, ShipmentInputBuilder> {
  @BuiltValueField(wireName: r'carrier_code')
  String get carrierCode;

  @BuiltValueField(wireName: r'tracking_code')
  String get trackingCode;

  ShipmentInput._();

  factory ShipmentInput([void updates(ShipmentInputBuilder b)]) = _$ShipmentInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ShipmentInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ShipmentInput> get serializer => _$ShipmentInputSerializer();
}

class _$ShipmentInputSerializer implements PrimitiveSerializer<ShipmentInput> {
  @override
  final Iterable<Type> types = const [ShipmentInput, _$ShipmentInput];

  @override
  final String wireName = r'ShipmentInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ShipmentInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'carrier_code';
    yield serializers.serialize(
      object.carrierCode,
      specifiedType: const FullType(String),
    );
    yield r'tracking_code';
    yield serializers.serialize(
      object.trackingCode,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ShipmentInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ShipmentInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'carrier_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.carrierCode = valueDes;
          break;
        case r'tracking_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.trackingCode = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ShipmentInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ShipmentInputBuilder();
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
