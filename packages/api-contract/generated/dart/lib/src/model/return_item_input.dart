//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'return_item_input.g.dart';

/// ReturnItemInput
///
/// Properties:
/// * [orderLineId]
/// * [quantity]
@BuiltValue()
abstract class ReturnItemInput implements Built<ReturnItemInput, ReturnItemInputBuilder> {
  @BuiltValueField(wireName: r'order_line_id')
  String get orderLineId;

  @BuiltValueField(wireName: r'quantity')
  int get quantity;

  ReturnItemInput._();

  factory ReturnItemInput([void updates(ReturnItemInputBuilder b)]) = _$ReturnItemInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReturnItemInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReturnItemInput> get serializer => _$ReturnItemInputSerializer();
}

class _$ReturnItemInputSerializer implements PrimitiveSerializer<ReturnItemInput> {
  @override
  final Iterable<Type> types = const [ReturnItemInput, _$ReturnItemInput];

  @override
  final String wireName = r'ReturnItemInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReturnItemInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'order_line_id';
    yield serializers.serialize(
      object.orderLineId,
      specifiedType: const FullType(String),
    );
    yield r'quantity';
    yield serializers.serialize(
      object.quantity,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ReturnItemInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReturnItemInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'order_line_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.orderLineId = valueDes;
          break;
        case r'quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.quantity = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ReturnItemInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReturnItemInputBuilder();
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
