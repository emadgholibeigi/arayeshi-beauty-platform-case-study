//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'cart_create.g.dart';

/// CartCreate
///
/// Properties:
/// * [currency]
@BuiltValue()
abstract class CartCreate implements Built<CartCreate, CartCreateBuilder> {
  @BuiltValueField(wireName: r'currency')
  String? get currency;

  CartCreate._();

  factory CartCreate([void updates(CartCreateBuilder b)]) = _$CartCreate;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CartCreateBuilder b) => b
      ..currency = 'IRR';

  @BuiltValueSerializer(custom: true)
  static Serializer<CartCreate> get serializer => _$CartCreateSerializer();
}

class _$CartCreateSerializer implements PrimitiveSerializer<CartCreate> {
  @override
  final Iterable<Type> types = const [CartCreate, _$CartCreate];

  @override
  final String wireName = r'CartCreate';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CartCreate object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.currency != null) {
      yield r'currency';
      yield serializers.serialize(
        object.currency,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    CartCreate object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CartCreateBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'currency':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.currency = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CartCreate deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CartCreateBuilder();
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
