//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/commerce_address.dart';
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/gift_input.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'checkout_input.g.dart';

/// CheckoutInput
///
/// Properties:
/// * [address]
/// * [shippingSelections]
/// * [couponCode]
/// * [ageConfirmed]
/// * [acceptChanges]
/// * [gift]
@BuiltValue()
abstract class CheckoutInput implements Built<CheckoutInput, CheckoutInputBuilder> {
  @BuiltValueField(wireName: r'address')
  CommerceAddress get address;

  @BuiltValueField(wireName: r'shipping_selections')
  BuiltMap<String, BuiltMap<String, JsonObject?>>? get shippingSelections;

  @BuiltValueField(wireName: r'coupon_code')
  String? get couponCode;

  @BuiltValueField(wireName: r'age_confirmed')
  bool? get ageConfirmed;

  @BuiltValueField(wireName: r'accept_changes')
  bool? get acceptChanges;

  @BuiltValueField(wireName: r'gift')
  GiftInput? get gift;

  CheckoutInput._();

  factory CheckoutInput([void updates(CheckoutInputBuilder b)]) = _$CheckoutInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CheckoutInputBuilder b) => b
      ..ageConfirmed = false
      ..acceptChanges = false;

  @BuiltValueSerializer(custom: true)
  static Serializer<CheckoutInput> get serializer => _$CheckoutInputSerializer();
}

class _$CheckoutInputSerializer implements PrimitiveSerializer<CheckoutInput> {
  @override
  final Iterable<Type> types = const [CheckoutInput, _$CheckoutInput];

  @override
  final String wireName = r'CheckoutInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CheckoutInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'address';
    yield serializers.serialize(
      object.address,
      specifiedType: const FullType(CommerceAddress),
    );
    if (object.shippingSelections != null) {
      yield r'shipping_selections';
      yield serializers.serialize(
        object.shippingSelections,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
      );
    }
    if (object.couponCode != null) {
      yield r'coupon_code';
      yield serializers.serialize(
        object.couponCode,
        specifiedType: const FullType(String),
      );
    }
    if (object.ageConfirmed != null) {
      yield r'age_confirmed';
      yield serializers.serialize(
        object.ageConfirmed,
        specifiedType: const FullType(bool),
      );
    }
    if (object.acceptChanges != null) {
      yield r'accept_changes';
      yield serializers.serialize(
        object.acceptChanges,
        specifiedType: const FullType(bool),
      );
    }
    if (object.gift != null) {
      yield r'gift';
      yield serializers.serialize(
        object.gift,
        specifiedType: const FullType(GiftInput),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    CheckoutInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CheckoutInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'address':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(CommerceAddress),
          ) as CommerceAddress;
          result.address.replace(valueDes);
          break;
        case r'shipping_selections':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltMap<String, BuiltMap<String, JsonObject?>>?;
          if (valueDes == null) continue;
          result.shippingSelections.replace(valueDes);
          break;
        case r'coupon_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.couponCode = valueDes;
          break;
        case r'age_confirmed':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.ageConfirmed = valueDes;
          break;
        case r'accept_changes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.acceptChanges = valueDes;
          break;
        case r'gift':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(GiftInput),
          ) as GiftInput?;
          if (valueDes == null) continue;
          result.gift.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CheckoutInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CheckoutInputBuilder();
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
