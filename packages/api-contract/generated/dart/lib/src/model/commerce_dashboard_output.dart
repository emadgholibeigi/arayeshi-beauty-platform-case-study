//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'commerce_dashboard_output.g.dart';

/// CommerceDashboardOutput
///
/// Properties:
/// * [activeCarts]
/// * [liveCheckouts]
/// * [expiredReservations]
/// * [payments]
/// * [orders]
/// * [sellerOrders]
/// * [webhookFailures]
/// * [reconciliationVariances]
@BuiltValue()
abstract class CommerceDashboardOutput implements Built<CommerceDashboardOutput, CommerceDashboardOutputBuilder> {
  @BuiltValueField(wireName: r'active_carts')
  int get activeCarts;

  @BuiltValueField(wireName: r'live_checkouts')
  int get liveCheckouts;

  @BuiltValueField(wireName: r'expired_reservations')
  int get expiredReservations;

  @BuiltValueField(wireName: r'payments')
  BuiltMap<String, int> get payments;

  @BuiltValueField(wireName: r'orders')
  int get orders;

  @BuiltValueField(wireName: r'seller_orders')
  int get sellerOrders;

  @BuiltValueField(wireName: r'webhook_failures')
  int get webhookFailures;

  @BuiltValueField(wireName: r'reconciliation_variances')
  int get reconciliationVariances;

  CommerceDashboardOutput._();

  factory CommerceDashboardOutput([void updates(CommerceDashboardOutputBuilder b)]) = _$CommerceDashboardOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CommerceDashboardOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CommerceDashboardOutput> get serializer => _$CommerceDashboardOutputSerializer();
}

class _$CommerceDashboardOutputSerializer implements PrimitiveSerializer<CommerceDashboardOutput> {
  @override
  final Iterable<Type> types = const [CommerceDashboardOutput, _$CommerceDashboardOutput];

  @override
  final String wireName = r'CommerceDashboardOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CommerceDashboardOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'active_carts';
    yield serializers.serialize(
      object.activeCarts,
      specifiedType: const FullType(int),
    );
    yield r'live_checkouts';
    yield serializers.serialize(
      object.liveCheckouts,
      specifiedType: const FullType(int),
    );
    yield r'expired_reservations';
    yield serializers.serialize(
      object.expiredReservations,
      specifiedType: const FullType(int),
    );
    yield r'payments';
    yield serializers.serialize(
      object.payments,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType(int)]),
    );
    yield r'orders';
    yield serializers.serialize(
      object.orders,
      specifiedType: const FullType(int),
    );
    yield r'seller_orders';
    yield serializers.serialize(
      object.sellerOrders,
      specifiedType: const FullType(int),
    );
    yield r'webhook_failures';
    yield serializers.serialize(
      object.webhookFailures,
      specifiedType: const FullType(int),
    );
    yield r'reconciliation_variances';
    yield serializers.serialize(
      object.reconciliationVariances,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CommerceDashboardOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CommerceDashboardOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'active_carts':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.activeCarts = valueDes;
          break;
        case r'live_checkouts':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.liveCheckouts = valueDes;
          break;
        case r'expired_reservations':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.expiredReservations = valueDes;
          break;
        case r'payments':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType(int)]),
          ) as BuiltMap<String, int>;
          result.payments.replace(valueDes);
          break;
        case r'orders':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.orders = valueDes;
          break;
        case r'seller_orders':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.sellerOrders = valueDes;
          break;
        case r'webhook_failures':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.webhookFailures = valueDes;
          break;
        case r'reconciliation_variances':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.reconciliationVariances = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CommerceDashboardOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CommerceDashboardOutputBuilder();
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
