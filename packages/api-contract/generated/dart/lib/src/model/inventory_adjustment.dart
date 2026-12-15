//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'inventory_adjustment.g.dart';

/// InventoryAdjustment
///
/// Properties:
/// * [stockItemId]
/// * [onHandDelta]
/// * [damagedDelta]
/// * [reasonCode]
/// * [referenceType]
/// * [referenceId]
/// * [idempotencyKey]
/// * [sourceLabel]
/// * [sourceTimestamp]
@BuiltValue()
abstract class InventoryAdjustment implements Built<InventoryAdjustment, InventoryAdjustmentBuilder> {
  @BuiltValueField(wireName: r'stock_item_id')
  String get stockItemId;

  @BuiltValueField(wireName: r'on_hand_delta')
  int get onHandDelta;

  @BuiltValueField(wireName: r'damaged_delta')
  int? get damagedDelta;

  @BuiltValueField(wireName: r'reason_code')
  String get reasonCode;

  @BuiltValueField(wireName: r'reference_type')
  String get referenceType;

  @BuiltValueField(wireName: r'reference_id')
  String get referenceId;

  @BuiltValueField(wireName: r'idempotency_key')
  String get idempotencyKey;

  @BuiltValueField(wireName: r'source_label')
  String get sourceLabel;

  @BuiltValueField(wireName: r'source_timestamp')
  DateTime get sourceTimestamp;

  InventoryAdjustment._();

  factory InventoryAdjustment([void updates(InventoryAdjustmentBuilder b)]) = _$InventoryAdjustment;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(InventoryAdjustmentBuilder b) => b
      ..damagedDelta = 0;

  @BuiltValueSerializer(custom: true)
  static Serializer<InventoryAdjustment> get serializer => _$InventoryAdjustmentSerializer();
}

class _$InventoryAdjustmentSerializer implements PrimitiveSerializer<InventoryAdjustment> {
  @override
  final Iterable<Type> types = const [InventoryAdjustment, _$InventoryAdjustment];

  @override
  final String wireName = r'InventoryAdjustment';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    InventoryAdjustment object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'stock_item_id';
    yield serializers.serialize(
      object.stockItemId,
      specifiedType: const FullType(String),
    );
    yield r'on_hand_delta';
    yield serializers.serialize(
      object.onHandDelta,
      specifiedType: const FullType(int),
    );
    if (object.damagedDelta != null) {
      yield r'damaged_delta';
      yield serializers.serialize(
        object.damagedDelta,
        specifiedType: const FullType(int),
      );
    }
    yield r'reason_code';
    yield serializers.serialize(
      object.reasonCode,
      specifiedType: const FullType(String),
    );
    yield r'reference_type';
    yield serializers.serialize(
      object.referenceType,
      specifiedType: const FullType(String),
    );
    yield r'reference_id';
    yield serializers.serialize(
      object.referenceId,
      specifiedType: const FullType(String),
    );
    yield r'idempotency_key';
    yield serializers.serialize(
      object.idempotencyKey,
      specifiedType: const FullType(String),
    );
    yield r'source_label';
    yield serializers.serialize(
      object.sourceLabel,
      specifiedType: const FullType(String),
    );
    yield r'source_timestamp';
    yield serializers.serialize(
      object.sourceTimestamp,
      specifiedType: const FullType(DateTime),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    InventoryAdjustment object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required InventoryAdjustmentBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'stock_item_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.stockItemId = valueDes;
          break;
        case r'on_hand_delta':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.onHandDelta = valueDes;
          break;
        case r'damaged_delta':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.damagedDelta = valueDes;
          break;
        case r'reason_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reasonCode = valueDes;
          break;
        case r'reference_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.referenceType = valueDes;
          break;
        case r'reference_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.referenceId = valueDes;
          break;
        case r'idempotency_key':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.idempotencyKey = valueDes;
          break;
        case r'source_label':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sourceLabel = valueDes;
          break;
        case r'source_timestamp':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.sourceTimestamp = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  InventoryAdjustment deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = InventoryAdjustmentBuilder();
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
