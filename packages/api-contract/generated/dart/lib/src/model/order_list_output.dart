//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/order_output.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'order_list_output.g.dart';

/// OrderListOutput
///
/// Properties:
/// * [results]
@BuiltValue()
abstract class OrderListOutput implements Built<OrderListOutput, OrderListOutputBuilder> {
  @BuiltValueField(wireName: r'results')
  BuiltList<OrderOutput> get results;

  OrderListOutput._();

  factory OrderListOutput([void updates(OrderListOutputBuilder b)]) = _$OrderListOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(OrderListOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<OrderListOutput> get serializer => _$OrderListOutputSerializer();
}

class _$OrderListOutputSerializer implements PrimitiveSerializer<OrderListOutput> {
  @override
  final Iterable<Type> types = const [OrderListOutput, _$OrderListOutput];

  @override
  final String wireName = r'OrderListOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    OrderListOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'results';
    yield serializers.serialize(
      object.results,
      specifiedType: const FullType(BuiltList, [FullType(OrderOutput)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    OrderListOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required OrderListOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'results':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(OrderOutput)]),
          ) as BuiltList<OrderOutput>;
          result.results.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  OrderListOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = OrderListOutputBuilder();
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
