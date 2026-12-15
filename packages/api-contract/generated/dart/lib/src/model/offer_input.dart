//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'offer_input.g.dart';

/// OfferInput
///
/// Properties:
/// * [skuId]
/// * [warehouseId]
/// * [leadTimeHours]
/// * [minOrderQuantity]
/// * [maxOrderQuantity]
/// * [authenticityPolicy]
/// * [returnPolicy]
/// * [sourceLabel]
/// * [sourceTimestamp]
@BuiltValue()
abstract class OfferInput implements Built<OfferInput, OfferInputBuilder> {
  @BuiltValueField(wireName: r'sku_id')
  String get skuId;

  @BuiltValueField(wireName: r'warehouse_id')
  String get warehouseId;

  @BuiltValueField(wireName: r'lead_time_hours')
  int? get leadTimeHours;

  @BuiltValueField(wireName: r'min_order_quantity')
  int? get minOrderQuantity;

  @BuiltValueField(wireName: r'max_order_quantity')
  int? get maxOrderQuantity;

  @BuiltValueField(wireName: r'authenticity_policy')
  String get authenticityPolicy;

  @BuiltValueField(wireName: r'return_policy')
  String get returnPolicy;

  @BuiltValueField(wireName: r'source_label')
  String get sourceLabel;

  @BuiltValueField(wireName: r'source_timestamp')
  DateTime get sourceTimestamp;

  OfferInput._();

  factory OfferInput([void updates(OfferInputBuilder b)]) = _$OfferInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(OfferInputBuilder b) => b
      ..leadTimeHours = 24
      ..minOrderQuantity = 1
      ..maxOrderQuantity = 10;

  @BuiltValueSerializer(custom: true)
  static Serializer<OfferInput> get serializer => _$OfferInputSerializer();
}

class _$OfferInputSerializer implements PrimitiveSerializer<OfferInput> {
  @override
  final Iterable<Type> types = const [OfferInput, _$OfferInput];

  @override
  final String wireName = r'OfferInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    OfferInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'sku_id';
    yield serializers.serialize(
      object.skuId,
      specifiedType: const FullType(String),
    );
    yield r'warehouse_id';
    yield serializers.serialize(
      object.warehouseId,
      specifiedType: const FullType(String),
    );
    if (object.leadTimeHours != null) {
      yield r'lead_time_hours';
      yield serializers.serialize(
        object.leadTimeHours,
        specifiedType: const FullType(int),
      );
    }
    if (object.minOrderQuantity != null) {
      yield r'min_order_quantity';
      yield serializers.serialize(
        object.minOrderQuantity,
        specifiedType: const FullType(int),
      );
    }
    if (object.maxOrderQuantity != null) {
      yield r'max_order_quantity';
      yield serializers.serialize(
        object.maxOrderQuantity,
        specifiedType: const FullType(int),
      );
    }
    yield r'authenticity_policy';
    yield serializers.serialize(
      object.authenticityPolicy,
      specifiedType: const FullType(String),
    );
    yield r'return_policy';
    yield serializers.serialize(
      object.returnPolicy,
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
    OfferInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required OfferInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'sku_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.skuId = valueDes;
          break;
        case r'warehouse_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.warehouseId = valueDes;
          break;
        case r'lead_time_hours':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.leadTimeHours = valueDes;
          break;
        case r'min_order_quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.minOrderQuantity = valueDes;
          break;
        case r'max_order_quantity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.maxOrderQuantity = valueDes;
          break;
        case r'authenticity_policy':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.authenticityPolicy = valueDes;
          break;
        case r'return_policy':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.returnPolicy = valueDes;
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
  OfferInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = OfferInputBuilder();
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
