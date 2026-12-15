//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'stock_ensure.g.dart';

/// StockEnsure
///
/// Properties:
/// * [warehouseId]
/// * [skuId]
/// * [sourceLabel]
@BuiltValue()
abstract class StockEnsure implements Built<StockEnsure, StockEnsureBuilder> {
  @BuiltValueField(wireName: r'warehouse_id')
  String get warehouseId;

  @BuiltValueField(wireName: r'sku_id')
  String get skuId;

  @BuiltValueField(wireName: r'source_label')
  String get sourceLabel;

  StockEnsure._();

  factory StockEnsure([void updates(StockEnsureBuilder b)]) = _$StockEnsure;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(StockEnsureBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<StockEnsure> get serializer => _$StockEnsureSerializer();
}

class _$StockEnsureSerializer implements PrimitiveSerializer<StockEnsure> {
  @override
  final Iterable<Type> types = const [StockEnsure, _$StockEnsure];

  @override
  final String wireName = r'StockEnsure';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    StockEnsure object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'warehouse_id';
    yield serializers.serialize(
      object.warehouseId,
      specifiedType: const FullType(String),
    );
    yield r'sku_id';
    yield serializers.serialize(
      object.skuId,
      specifiedType: const FullType(String),
    );
    yield r'source_label';
    yield serializers.serialize(
      object.sourceLabel,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    StockEnsure object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required StockEnsureBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'warehouse_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.warehouseId = valueDes;
          break;
        case r'sku_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.skuId = valueDes;
          break;
        case r'source_label':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sourceLabel = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  StockEnsure deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = StockEnsureBuilder();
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
