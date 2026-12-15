//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/commerce_address.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'shipping_options_input.g.dart';

/// ShippingOptionsInput
///
/// Properties:
/// * [address]
@BuiltValue()
abstract class ShippingOptionsInput implements Built<ShippingOptionsInput, ShippingOptionsInputBuilder> {
  @BuiltValueField(wireName: r'address')
  CommerceAddress get address;

  ShippingOptionsInput._();

  factory ShippingOptionsInput([void updates(ShippingOptionsInputBuilder b)]) = _$ShippingOptionsInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ShippingOptionsInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ShippingOptionsInput> get serializer => _$ShippingOptionsInputSerializer();
}

class _$ShippingOptionsInputSerializer implements PrimitiveSerializer<ShippingOptionsInput> {
  @override
  final Iterable<Type> types = const [ShippingOptionsInput, _$ShippingOptionsInput];

  @override
  final String wireName = r'ShippingOptionsInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ShippingOptionsInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'address';
    yield serializers.serialize(
      object.address,
      specifiedType: const FullType(CommerceAddress),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ShippingOptionsInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ShippingOptionsInputBuilder result,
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
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ShippingOptionsInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ShippingOptionsInputBuilder();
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
