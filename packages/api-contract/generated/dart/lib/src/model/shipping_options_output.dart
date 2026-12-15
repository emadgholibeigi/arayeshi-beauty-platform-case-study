//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/seller_shipping_output.dart';
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/shipping_zone_output.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'shipping_options_output.g.dart';

/// ShippingOptionsOutput
///
/// Properties:
/// * [zone]
/// * [sellers]
@BuiltValue()
abstract class ShippingOptionsOutput implements Built<ShippingOptionsOutput, ShippingOptionsOutputBuilder> {
  @BuiltValueField(wireName: r'zone')
  ShippingZoneOutput get zone;

  @BuiltValueField(wireName: r'sellers')
  BuiltList<SellerShippingOutput> get sellers;

  ShippingOptionsOutput._();

  factory ShippingOptionsOutput([void updates(ShippingOptionsOutputBuilder b)]) = _$ShippingOptionsOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ShippingOptionsOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ShippingOptionsOutput> get serializer => _$ShippingOptionsOutputSerializer();
}

class _$ShippingOptionsOutputSerializer implements PrimitiveSerializer<ShippingOptionsOutput> {
  @override
  final Iterable<Type> types = const [ShippingOptionsOutput, _$ShippingOptionsOutput];

  @override
  final String wireName = r'ShippingOptionsOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ShippingOptionsOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'zone';
    yield serializers.serialize(
      object.zone,
      specifiedType: const FullType(ShippingZoneOutput),
    );
    yield r'sellers';
    yield serializers.serialize(
      object.sellers,
      specifiedType: const FullType(BuiltList, [FullType(SellerShippingOutput)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ShippingOptionsOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ShippingOptionsOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'zone':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ShippingZoneOutput),
          ) as ShippingZoneOutput;
          result.zone.replace(valueDes);
          break;
        case r'sellers':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(SellerShippingOutput)]),
          ) as BuiltList<SellerShippingOutput>;
          result.sellers.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ShippingOptionsOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ShippingOptionsOutputBuilder();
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
