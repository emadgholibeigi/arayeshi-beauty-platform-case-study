//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/fulfillment_mode_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'cart_line_input.g.dart';

/// CartLineInput
///
/// Properties:
/// * [offerId]
/// * [quantity]
/// * [fulfillmentMode]
@BuiltValue()
abstract class CartLineInput implements Built<CartLineInput, CartLineInputBuilder> {
  @BuiltValueField(wireName: r'offer_id')
  String get offerId;

  @BuiltValueField(wireName: r'quantity')
  int get quantity;

  @BuiltValueField(wireName: r'fulfillment_mode')
  FulfillmentModeEnum? get fulfillmentMode;
  // enum fulfillmentModeEnum {  regular,  preorder,  };

  CartLineInput._();

  factory CartLineInput([void updates(CartLineInputBuilder b)]) = _$CartLineInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CartLineInputBuilder b) => b
      ..fulfillmentMode = FulfillmentModeEnum.regular;

  @BuiltValueSerializer(custom: true)
  static Serializer<CartLineInput> get serializer => _$CartLineInputSerializer();
}

class _$CartLineInputSerializer implements PrimitiveSerializer<CartLineInput> {
  @override
  final Iterable<Type> types = const [CartLineInput, _$CartLineInput];

  @override
  final String wireName = r'CartLineInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CartLineInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'offer_id';
    yield serializers.serialize(
      object.offerId,
      specifiedType: const FullType(String),
    );
    yield r'quantity';
    yield serializers.serialize(
      object.quantity,
      specifiedType: const FullType(int),
    );
    if (object.fulfillmentMode != null) {
      yield r'fulfillment_mode';
      yield serializers.serialize(
        object.fulfillmentMode,
        specifiedType: const FullType(FulfillmentModeEnum),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    CartLineInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CartLineInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'offer_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.offerId = valueDes;
          break;
        case r'quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.quantity = valueDes;
          break;
        case r'fulfillment_mode':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(FulfillmentModeEnum),
          ) as FulfillmentModeEnum?;
          if (valueDes == null) continue;
          result.fulfillmentMode = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CartLineInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CartLineInputBuilder();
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
