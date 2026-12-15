//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'checkout_totals.g.dart';

/// CheckoutTotals
///
/// Properties:
/// * [subtotalMinor]
/// * [itemDiscountMinor]
/// * [orderDiscountMinor]
/// * [shippingMinor]
/// * [shippingDiscountMinor]
/// * [taxMinor]
/// * [giftWrapMinor]
/// * [totalMinor]
@BuiltValue()
abstract class CheckoutTotals implements Built<CheckoutTotals, CheckoutTotalsBuilder> {
  @BuiltValueField(wireName: r'subtotal_minor')
  int get subtotalMinor;

  @BuiltValueField(wireName: r'item_discount_minor')
  int get itemDiscountMinor;

  @BuiltValueField(wireName: r'order_discount_minor')
  int get orderDiscountMinor;

  @BuiltValueField(wireName: r'shipping_minor')
  int get shippingMinor;

  @BuiltValueField(wireName: r'shipping_discount_minor')
  int get shippingDiscountMinor;

  @BuiltValueField(wireName: r'tax_minor')
  int get taxMinor;

  @BuiltValueField(wireName: r'gift_wrap_minor')
  int get giftWrapMinor;

  @BuiltValueField(wireName: r'total_minor')
  int get totalMinor;

  CheckoutTotals._();

  factory CheckoutTotals([void updates(CheckoutTotalsBuilder b)]) = _$CheckoutTotals;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CheckoutTotalsBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CheckoutTotals> get serializer => _$CheckoutTotalsSerializer();
}

class _$CheckoutTotalsSerializer implements PrimitiveSerializer<CheckoutTotals> {
  @override
  final Iterable<Type> types = const [CheckoutTotals, _$CheckoutTotals];

  @override
  final String wireName = r'CheckoutTotals';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CheckoutTotals object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'subtotal_minor';
    yield serializers.serialize(
      object.subtotalMinor,
      specifiedType: const FullType(int),
    );
    yield r'item_discount_minor';
    yield serializers.serialize(
      object.itemDiscountMinor,
      specifiedType: const FullType(int),
    );
    yield r'order_discount_minor';
    yield serializers.serialize(
      object.orderDiscountMinor,
      specifiedType: const FullType(int),
    );
    yield r'shipping_minor';
    yield serializers.serialize(
      object.shippingMinor,
      specifiedType: const FullType(int),
    );
    yield r'shipping_discount_minor';
    yield serializers.serialize(
      object.shippingDiscountMinor,
      specifiedType: const FullType(int),
    );
    yield r'tax_minor';
    yield serializers.serialize(
      object.taxMinor,
      specifiedType: const FullType(int),
    );
    yield r'gift_wrap_minor';
    yield serializers.serialize(
      object.giftWrapMinor,
      specifiedType: const FullType(int),
    );
    yield r'total_minor';
    yield serializers.serialize(
      object.totalMinor,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CheckoutTotals object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CheckoutTotalsBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'subtotal_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.subtotalMinor = valueDes;
          break;
        case r'item_discount_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.itemDiscountMinor = valueDes;
          break;
        case r'order_discount_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.orderDiscountMinor = valueDes;
          break;
        case r'shipping_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.shippingMinor = valueDes;
          break;
        case r'shipping_discount_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.shippingDiscountMinor = valueDes;
          break;
        case r'tax_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.taxMinor = valueDes;
          break;
        case r'gift_wrap_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.giftWrapMinor = valueDes;
          break;
        case r'total_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.totalMinor = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CheckoutTotals deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CheckoutTotalsBuilder();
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
