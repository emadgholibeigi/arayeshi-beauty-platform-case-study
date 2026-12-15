//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/order_line_output.dart';
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/timeline_output.dart';
import 'package:arayeshi_api/src/model/seller_summary.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_order_output.g.dart';

/// SellerOrderOutput
///
/// Properties:
/// * [id]
/// * [publicNumber]
/// * [seller]
/// * [status]
/// * [totals]
/// * [shipping]
/// * [dispatchDueAt]
/// * [lines]
/// * [timeline]
@BuiltValue()
abstract class SellerOrderOutput implements Built<SellerOrderOutput, SellerOrderOutputBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'public_number')
  String get publicNumber;

  @BuiltValueField(wireName: r'seller')
  SellerSummary get seller;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'totals')
  BuiltMap<String, JsonObject?> get totals;

  @BuiltValueField(wireName: r'shipping')
  BuiltMap<String, JsonObject?> get shipping;

  @BuiltValueField(wireName: r'dispatch_due_at')
  DateTime get dispatchDueAt;

  @BuiltValueField(wireName: r'lines')
  BuiltList<OrderLineOutput> get lines;

  @BuiltValueField(wireName: r'timeline')
  BuiltList<TimelineOutput> get timeline;

  SellerOrderOutput._();

  factory SellerOrderOutput([void updates(SellerOrderOutputBuilder b)]) = _$SellerOrderOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SellerOrderOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SellerOrderOutput> get serializer => _$SellerOrderOutputSerializer();
}

class _$SellerOrderOutputSerializer implements PrimitiveSerializer<SellerOrderOutput> {
  @override
  final Iterable<Type> types = const [SellerOrderOutput, _$SellerOrderOutput];

  @override
  final String wireName = r'SellerOrderOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SellerOrderOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'public_number';
    yield serializers.serialize(
      object.publicNumber,
      specifiedType: const FullType(String),
    );
    yield r'seller';
    yield serializers.serialize(
      object.seller,
      specifiedType: const FullType(SellerSummary),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'totals';
    yield serializers.serialize(
      object.totals,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    yield r'shipping';
    yield serializers.serialize(
      object.shipping,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    yield r'dispatch_due_at';
    yield serializers.serialize(
      object.dispatchDueAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'lines';
    yield serializers.serialize(
      object.lines,
      specifiedType: const FullType(BuiltList, [FullType(OrderLineOutput)]),
    );
    yield r'timeline';
    yield serializers.serialize(
      object.timeline,
      specifiedType: const FullType(BuiltList, [FullType(TimelineOutput)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SellerOrderOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SellerOrderOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.id = valueDes;
          break;
        case r'public_number':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.publicNumber = valueDes;
          break;
        case r'seller':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SellerSummary),
          ) as SellerSummary;
          result.seller.replace(valueDes);
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'totals':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.totals.replace(valueDes);
          break;
        case r'shipping':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.shipping.replace(valueDes);
          break;
        case r'dispatch_due_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.dispatchDueAt = valueDes;
          break;
        case r'lines':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(OrderLineOutput)]),
          ) as BuiltList<OrderLineOutput>;
          result.lines.replace(valueDes);
          break;
        case r'timeline':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(TimelineOutput)]),
          ) as BuiltList<TimelineOutput>;
          result.timeline.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SellerOrderOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SellerOrderOutputBuilder();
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
