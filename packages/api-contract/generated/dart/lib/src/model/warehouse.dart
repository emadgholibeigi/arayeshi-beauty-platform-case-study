//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/warehouse_status_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'warehouse.g.dart';

/// Warehouse
///
/// Properties:
/// * [id]
/// * [address]
/// * [maskedAddress]
/// * [createdAt]
/// * [updatedAt]
/// * [code]
/// * [name]
/// * [timezone]
/// * [serviceZones]
/// * [dailyCapacity]
/// * [storageConditions]
/// * [status]
/// * [seller]
@BuiltValue()
abstract class Warehouse implements Built<Warehouse, WarehouseBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'address')
  JsonObject? get address;

  @BuiltValueField(wireName: r'masked_address')
  String get maskedAddress;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'code')
  String get code;

  @BuiltValueField(wireName: r'name')
  String get name;

  @BuiltValueField(wireName: r'timezone')
  String? get timezone;

  @BuiltValueField(wireName: r'service_zones')
  JsonObject? get serviceZones;

  @BuiltValueField(wireName: r'daily_capacity')
  int? get dailyCapacity;

  @BuiltValueField(wireName: r'storage_conditions')
  JsonObject? get storageConditions;

  @BuiltValueField(wireName: r'status')
  WarehouseStatusEnum? get status;
  // enum statusEnum {  active,  paused,  suspended,  };

  @BuiltValueField(wireName: r'seller')
  String get seller;

  Warehouse._();

  factory Warehouse([void updates(WarehouseBuilder b)]) = _$Warehouse;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(WarehouseBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<Warehouse> get serializer => _$WarehouseSerializer();
}

class _$WarehouseSerializer implements PrimitiveSerializer<Warehouse> {
  @override
  final Iterable<Type> types = const [Warehouse, _$Warehouse];

  @override
  final String wireName = r'Warehouse';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    Warehouse object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'address';
    yield object.address == null ? null : serializers.serialize(
      object.address,
      specifiedType: const FullType.nullable(JsonObject),
    );
    yield r'masked_address';
    yield serializers.serialize(
      object.maskedAddress,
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
    yield r'code';
    yield serializers.serialize(
      object.code,
      specifiedType: const FullType(String),
    );
    yield r'name';
    yield serializers.serialize(
      object.name,
      specifiedType: const FullType(String),
    );
    if (object.timezone != null) {
      yield r'timezone';
      yield serializers.serialize(
        object.timezone,
        specifiedType: const FullType(String),
      );
    }
    if (object.serviceZones != null) {
      yield r'service_zones';
      yield serializers.serialize(
        object.serviceZones,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.dailyCapacity != null) {
      yield r'daily_capacity';
      yield serializers.serialize(
        object.dailyCapacity,
        specifiedType: const FullType(int),
      );
    }
    if (object.storageConditions != null) {
      yield r'storage_conditions';
      yield serializers.serialize(
        object.storageConditions,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.status != null) {
      yield r'status';
      yield serializers.serialize(
        object.status,
        specifiedType: const FullType(WarehouseStatusEnum),
      );
    }
    yield r'seller';
    yield serializers.serialize(
      object.seller,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    Warehouse object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required WarehouseBuilder result,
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
        case r'address':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.address = valueDes;
          break;
        case r'masked_address':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.maskedAddress = valueDes;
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
        case r'code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.code = valueDes;
          break;
        case r'name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.name = valueDes;
          break;
        case r'timezone':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.timezone = valueDes;
          break;
        case r'service_zones':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.serviceZones = valueDes;
          break;
        case r'daily_capacity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.dailyCapacity = valueDes;
          break;
        case r'storage_conditions':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.storageConditions = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(WarehouseStatusEnum),
          ) as WarehouseStatusEnum?;
          if (valueDes == null) continue;
          result.status = valueDes;
          break;
        case r'seller':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.seller = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  Warehouse deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = WarehouseBuilder();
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
