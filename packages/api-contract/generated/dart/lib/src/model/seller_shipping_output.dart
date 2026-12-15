//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/pickup_point_output.dart';
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/shipping_rate_output.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_shipping_output.g.dart';

/// SellerShippingOutput
///
/// Properties:
/// * [sellerId]
/// * [sellerName]
/// * [quantity]
/// * [rates]
/// * [pickupPoints]
@BuiltValue()
abstract class SellerShippingOutput implements Built<SellerShippingOutput, SellerShippingOutputBuilder> {
  @BuiltValueField(wireName: r'seller_id')
  String get sellerId;

  @BuiltValueField(wireName: r'seller_name')
  String get sellerName;

  @BuiltValueField(wireName: r'quantity')
  int get quantity;

  @BuiltValueField(wireName: r'rates')
  BuiltList<ShippingRateOutput> get rates;

  @BuiltValueField(wireName: r'pickup_points')
  BuiltList<PickupPointOutput> get pickupPoints;

  SellerShippingOutput._();

  factory SellerShippingOutput([void updates(SellerShippingOutputBuilder b)]) = _$SellerShippingOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SellerShippingOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SellerShippingOutput> get serializer => _$SellerShippingOutputSerializer();
}

class _$SellerShippingOutputSerializer implements PrimitiveSerializer<SellerShippingOutput> {
  @override
  final Iterable<Type> types = const [SellerShippingOutput, _$SellerShippingOutput];

  @override
  final String wireName = r'SellerShippingOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SellerShippingOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'seller_id';
    yield serializers.serialize(
      object.sellerId,
      specifiedType: const FullType(String),
    );
    yield r'seller_name';
    yield serializers.serialize(
      object.sellerName,
      specifiedType: const FullType(String),
    );
    yield r'quantity';
    yield serializers.serialize(
      object.quantity,
      specifiedType: const FullType(int),
    );
    yield r'rates';
    yield serializers.serialize(
      object.rates,
      specifiedType: const FullType(BuiltList, [FullType(ShippingRateOutput)]),
    );
    yield r'pickup_points';
    yield serializers.serialize(
      object.pickupPoints,
      specifiedType: const FullType(BuiltList, [FullType(PickupPointOutput)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SellerShippingOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SellerShippingOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'seller_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sellerId = valueDes;
          break;
        case r'seller_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sellerName = valueDes;
          break;
        case r'quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.quantity = valueDes;
          break;
        case r'rates':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(ShippingRateOutput)]),
          ) as BuiltList<ShippingRateOutput>;
          result.rates.replace(valueDes);
          break;
        case r'pickup_points':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(PickupPointOutput)]),
          ) as BuiltList<PickupPointOutput>;
          result.pickupPoints.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SellerShippingOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SellerShippingOutputBuilder();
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
