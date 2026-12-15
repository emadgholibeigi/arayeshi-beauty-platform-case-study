//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'stock_item.g.dart';

/// StockItem
///
/// Properties:
/// * [id]
/// * [available]
/// * [skuCode]
/// * [warehouseCode]
/// * [createdAt]
/// * [updatedAt]
/// * [onHand]
/// * [reserved]
/// * [damaged]
/// * [safetyStock]
/// * [reorderPoint]
/// * [version]
/// * [sourceLabel]
/// * [sourceTimestamp]
/// * [freshnessExpiresAt]
/// * [warehouse]
/// * [sku]
@BuiltValue()
abstract class StockItem implements Built<StockItem, StockItemBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'available')
  int get available;

  @BuiltValueField(wireName: r'sku_code')
  String get skuCode;

  @BuiltValueField(wireName: r'warehouse_code')
  String get warehouseCode;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'on_hand')
  int get onHand;

  @BuiltValueField(wireName: r'reserved')
  int get reserved;

  @BuiltValueField(wireName: r'damaged')
  int get damaged;

  @BuiltValueField(wireName: r'safety_stock')
  int get safetyStock;

  @BuiltValueField(wireName: r'reorder_point')
  int get reorderPoint;

  @BuiltValueField(wireName: r'version')
  int get version;

  @BuiltValueField(wireName: r'source_label')
  String get sourceLabel;

  @BuiltValueField(wireName: r'source_timestamp')
  DateTime get sourceTimestamp;

  @BuiltValueField(wireName: r'freshness_expires_at')
  DateTime get freshnessExpiresAt;

  @BuiltValueField(wireName: r'warehouse')
  String get warehouse;

  @BuiltValueField(wireName: r'sku')
  String get sku;

  StockItem._();

  factory StockItem([void updates(StockItemBuilder b)]) = _$StockItem;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(StockItemBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<StockItem> get serializer => _$StockItemSerializer();
}

class _$StockItemSerializer implements PrimitiveSerializer<StockItem> {
  @override
  final Iterable<Type> types = const [StockItem, _$StockItem];

  @override
  final String wireName = r'StockItem';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    StockItem object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'available';
    yield serializers.serialize(
      object.available,
      specifiedType: const FullType(int),
    );
    yield r'sku_code';
    yield serializers.serialize(
      object.skuCode,
      specifiedType: const FullType(String),
    );
    yield r'warehouse_code';
    yield serializers.serialize(
      object.warehouseCode,
      specifiedType: const FullType(String),
    );
    yield r'created_at';
    yield serializers.serialize(
      object.createdAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'updated_at';
    yield serializers.serialize(
      object.updatedAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'on_hand';
    yield serializers.serialize(
      object.onHand,
      specifiedType: const FullType(int),
    );
    yield r'reserved';
    yield serializers.serialize(
      object.reserved,
      specifiedType: const FullType(int),
    );
    yield r'damaged';
    yield serializers.serialize(
      object.damaged,
      specifiedType: const FullType(int),
    );
    yield r'safety_stock';
    yield serializers.serialize(
      object.safetyStock,
      specifiedType: const FullType(int),
    );
    yield r'reorder_point';
    yield serializers.serialize(
      object.reorderPoint,
      specifiedType: const FullType(int),
    );
    yield r'version';
    yield serializers.serialize(
      object.version,
      specifiedType: const FullType(int),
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
    yield r'freshness_expires_at';
    yield serializers.serialize(
      object.freshnessExpiresAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'warehouse';
    yield serializers.serialize(
      object.warehouse,
      specifiedType: const FullType(String),
    );
    yield r'sku';
    yield serializers.serialize(
      object.sku,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    StockItem object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required StockItemBuilder result,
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
        case r'available':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.available = valueDes;
          break;
        case r'sku_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.skuCode = valueDes;
          break;
        case r'warehouse_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.warehouseCode = valueDes;
          break;
        case r'created_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.createdAt = valueDes;
          break;
        case r'updated_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.updatedAt = valueDes;
          break;
        case r'on_hand':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.onHand = valueDes;
          break;
        case r'reserved':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.reserved = valueDes;
          break;
        case r'damaged':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.damaged = valueDes;
          break;
        case r'safety_stock':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.safetyStock = valueDes;
          break;
        case r'reorder_point':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.reorderPoint = valueDes;
          break;
        case r'version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.version = valueDes;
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
        case r'freshness_expires_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.freshnessExpiresAt = valueDes;
          break;
        case r'warehouse':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.warehouse = valueDes;
          break;
        case r'sku':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sku = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  StockItem deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = StockItemBuilder();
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
