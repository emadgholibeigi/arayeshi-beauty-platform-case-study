//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/offer_status_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'offer.g.dart';

/// Offer
///
/// Properties:
/// * [id]
/// * [sellerName]
/// * [skuCode]
/// * [skuName]
/// * [warehouseName]
/// * [createdAt]
/// * [updatedAt]
/// * [salesChannel]
/// * [status]
/// * [leadTimeHours]
/// * [minOrderQuantity]
/// * [maxOrderQuantity]
/// * [authenticityPolicy]
/// * [returnPolicy]
/// * [warrantyText]
/// * [sourceLabel]
/// * [sourceTimestamp]
/// * [freshnessExpiresAt]
/// * [suspensionReason]
/// * [reviewedAt]
/// * [lockVersion]
/// * [seller]
/// * [sku]
/// * [warehouse]
/// * [createdBy]
/// * [reviewedBy]
@BuiltValue()
abstract class Offer implements Built<Offer, OfferBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'seller_name')
  String get sellerName;

  @BuiltValueField(wireName: r'sku_code')
  String get skuCode;

  @BuiltValueField(wireName: r'sku_name')
  String get skuName;

  @BuiltValueField(wireName: r'warehouse_name')
  String get warehouseName;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'sales_channel')
  String get salesChannel;

  @BuiltValueField(wireName: r'status')
  OfferStatusEnum get status;
  // enum statusEnum {  draft,  pending_review,  active,  paused,  suspended,  rejected,  archived,  };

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

  @BuiltValueField(wireName: r'warranty_text')
  String? get warrantyText;

  @BuiltValueField(wireName: r'source_label')
  String get sourceLabel;

  @BuiltValueField(wireName: r'source_timestamp')
  DateTime get sourceTimestamp;

  @BuiltValueField(wireName: r'freshness_expires_at')
  DateTime get freshnessExpiresAt;

  @BuiltValueField(wireName: r'suspension_reason')
  String get suspensionReason;

  @BuiltValueField(wireName: r'reviewed_at')
  DateTime? get reviewedAt;

  @BuiltValueField(wireName: r'lock_version')
  int get lockVersion;

  @BuiltValueField(wireName: r'seller')
  String get seller;

  @BuiltValueField(wireName: r'sku')
  String get sku;

  @BuiltValueField(wireName: r'warehouse')
  String get warehouse;

  @BuiltValueField(wireName: r'created_by')
  String get createdBy;

  @BuiltValueField(wireName: r'reviewed_by')
  String? get reviewedBy;

  Offer._();

  factory Offer([void updates(OfferBuilder b)]) = _$Offer;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(OfferBuilder b) => b
      ..salesChannel = 'marketplace';

  @BuiltValueSerializer(custom: true)
  static Serializer<Offer> get serializer => _$OfferSerializer();
}

class _$OfferSerializer implements PrimitiveSerializer<Offer> {
  @override
  final Iterable<Type> types = const [Offer, _$Offer];

  @override
  final String wireName = r'Offer';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    Offer object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'seller_name';
    yield serializers.serialize(
      object.sellerName,
      specifiedType: const FullType(String),
    );
    yield r'sku_code';
    yield serializers.serialize(
      object.skuCode,
      specifiedType: const FullType(String),
    );
    yield r'sku_name';
    yield serializers.serialize(
      object.skuName,
      specifiedType: const FullType(String),
    );
    yield r'warehouse_name';
    yield serializers.serialize(
      object.warehouseName,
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
    yield r'sales_channel';
    yield serializers.serialize(
      object.salesChannel,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(OfferStatusEnum),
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
    if (object.warrantyText != null) {
      yield r'warranty_text';
      yield serializers.serialize(
        object.warrantyText,
        specifiedType: const FullType(String),
      );
    }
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
    yield r'suspension_reason';
    yield serializers.serialize(
      object.suspensionReason,
      specifiedType: const FullType(String),
    );
    yield r'reviewed_at';
    yield object.reviewedAt == null ? null : serializers.serialize(
      object.reviewedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'lock_version';
    yield serializers.serialize(
      object.lockVersion,
      specifiedType: const FullType(int),
    );
    yield r'seller';
    yield serializers.serialize(
      object.seller,
      specifiedType: const FullType(String),
    );
    yield r'sku';
    yield serializers.serialize(
      object.sku,
      specifiedType: const FullType(String),
    );
    yield r'warehouse';
    yield serializers.serialize(
      object.warehouse,
      specifiedType: const FullType(String),
    );
    yield r'created_by';
    yield serializers.serialize(
      object.createdBy,
      specifiedType: const FullType(String),
    );
    yield r'reviewed_by';
    yield object.reviewedBy == null ? null : serializers.serialize(
      object.reviewedBy,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    Offer object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required OfferBuilder result,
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
        case r'seller_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sellerName = valueDes;
          break;
        case r'sku_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.skuCode = valueDes;
          break;
        case r'sku_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.skuName = valueDes;
          break;
        case r'warehouse_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.warehouseName = valueDes;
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
        case r'sales_channel':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.salesChannel = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(OfferStatusEnum),
          ) as OfferStatusEnum;
          result.status = valueDes;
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
        case r'warranty_text':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.warrantyText = valueDes;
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
        case r'suspension_reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.suspensionReason = valueDes;
          break;
        case r'reviewed_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.reviewedAt = valueDes;
          break;
        case r'lock_version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.lockVersion = valueDes;
          break;
        case r'seller':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.seller = valueDes;
          break;
        case r'sku':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sku = valueDes;
          break;
        case r'warehouse':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.warehouse = valueDes;
          break;
        case r'created_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.createdBy = valueDes;
          break;
        case r'reviewed_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.reviewedBy = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  Offer deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = OfferBuilder();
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
