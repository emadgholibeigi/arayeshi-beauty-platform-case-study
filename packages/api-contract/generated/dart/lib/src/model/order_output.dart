//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/seller_order_output.dart';
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/gift_receipt_output.dart';
import 'package:arayeshi_api/src/model/timeline_output.dart';
import 'package:arayeshi_api/src/model/invoice_output.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'order_output.g.dart';

/// OrderOutput
///
/// Properties:
/// * [id]
/// * [publicNumber]
/// * [status]
/// * [currency]
/// * [placedAt]
/// * [totals]
/// * [invoice]
/// * [giftReceipt]
/// * [sellerOrders]
/// * [timeline]
/// * [phaseBoundary]
@BuiltValue()
abstract class OrderOutput implements Built<OrderOutput, OrderOutputBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'public_number')
  String get publicNumber;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'currency')
  String get currency;

  @BuiltValueField(wireName: r'placed_at')
  DateTime get placedAt;

  @BuiltValueField(wireName: r'totals')
  BuiltMap<String, JsonObject?> get totals;

  @BuiltValueField(wireName: r'invoice')
  InvoiceOutput get invoice;

  @BuiltValueField(wireName: r'gift_receipt')
  GiftReceiptOutput? get giftReceipt;

  @BuiltValueField(wireName: r'seller_orders')
  BuiltList<SellerOrderOutput> get sellerOrders;

  @BuiltValueField(wireName: r'timeline')
  BuiltList<TimelineOutput> get timeline;

  @BuiltValueField(wireName: r'phase_boundary')
  String get phaseBoundary;

  OrderOutput._();

  factory OrderOutput([void updates(OrderOutputBuilder b)]) = _$OrderOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(OrderOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<OrderOutput> get serializer => _$OrderOutputSerializer();
}

class _$OrderOutputSerializer implements PrimitiveSerializer<OrderOutput> {
  @override
  final Iterable<Type> types = const [OrderOutput, _$OrderOutput];

  @override
  final String wireName = r'OrderOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    OrderOutput object, {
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
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'currency';
    yield serializers.serialize(
      object.currency,
      specifiedType: const FullType(String),
    );
    yield r'placed_at';
    yield serializers.serialize(
      object.placedAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'totals';
    yield serializers.serialize(
      object.totals,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    yield r'invoice';
    yield serializers.serialize(
      object.invoice,
      specifiedType: const FullType(InvoiceOutput),
    );
    yield r'gift_receipt';
    yield object.giftReceipt == null ? null : serializers.serialize(
      object.giftReceipt,
      specifiedType: const FullType.nullable(GiftReceiptOutput),
    );
    yield r'seller_orders';
    yield serializers.serialize(
      object.sellerOrders,
      specifiedType: const FullType(BuiltList, [FullType(SellerOrderOutput)]),
    );
    yield r'timeline';
    yield serializers.serialize(
      object.timeline,
      specifiedType: const FullType(BuiltList, [FullType(TimelineOutput)]),
    );
    yield r'phase_boundary';
    yield serializers.serialize(
      object.phaseBoundary,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    OrderOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required OrderOutputBuilder result,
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
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'currency':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.currency = valueDes;
          break;
        case r'placed_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.placedAt = valueDes;
          break;
        case r'totals':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.totals.replace(valueDes);
          break;
        case r'invoice':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(InvoiceOutput),
          ) as InvoiceOutput;
          result.invoice.replace(valueDes);
          break;
        case r'gift_receipt':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(GiftReceiptOutput),
          ) as GiftReceiptOutput?;
          if (valueDes == null) continue;
          result.giftReceipt.replace(valueDes);
          break;
        case r'seller_orders':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(SellerOrderOutput)]),
          ) as BuiltList<SellerOrderOutput>;
          result.sellerOrders.replace(valueDes);
          break;
        case r'timeline':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(TimelineOutput)]),
          ) as BuiltList<TimelineOutput>;
          result.timeline.replace(valueDes);
          break;
        case r'phase_boundary':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.phaseBoundary = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  OrderOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = OrderOutputBuilder();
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
