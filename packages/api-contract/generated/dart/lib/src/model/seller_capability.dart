//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/seller_capability_status_enum.dart';
import 'package:arayeshi_api/src/model/scope_type_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_capability.g.dart';

/// SellerCapability
///
/// Properties:
/// * [id]
/// * [createdAt]
/// * [updatedAt]
/// * [scopeType]
/// * [scopeId]
/// * [status]
/// * [validFrom]
/// * [validTo]
/// * [approvedAt]
/// * [decisionReason]
/// * [seller]
/// * [evidence]
/// * [approvedBy]
@BuiltValue()
abstract class SellerCapability implements Built<SellerCapability, SellerCapabilityBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'scope_type')
  ScopeTypeEnum get scopeType;
  // enum scopeTypeEnum {  brand,  category,  sku,  };

  @BuiltValueField(wireName: r'scope_id')
  String get scopeId;

  @BuiltValueField(wireName: r'status')
  SellerCapabilityStatusEnum get status;
  // enum statusEnum {  pending,  active,  suspended,  revoked,  };

  @BuiltValueField(wireName: r'valid_from')
  DateTime get validFrom;

  @BuiltValueField(wireName: r'valid_to')
  DateTime? get validTo;

  @BuiltValueField(wireName: r'approved_at')
  DateTime? get approvedAt;

  @BuiltValueField(wireName: r'decision_reason')
  String get decisionReason;

  @BuiltValueField(wireName: r'seller')
  String get seller;

  @BuiltValueField(wireName: r'evidence')
  String? get evidence;

  @BuiltValueField(wireName: r'approved_by')
  String? get approvedBy;

  SellerCapability._();

  factory SellerCapability([void updates(SellerCapabilityBuilder b)]) = _$SellerCapability;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SellerCapabilityBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SellerCapability> get serializer => _$SellerCapabilitySerializer();
}

class _$SellerCapabilitySerializer implements PrimitiveSerializer<SellerCapability> {
  @override
  final Iterable<Type> types = const [SellerCapability, _$SellerCapability];

  @override
  final String wireName = r'SellerCapability';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SellerCapability object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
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
    yield r'scope_type';
    yield serializers.serialize(
      object.scopeType,
      specifiedType: const FullType(ScopeTypeEnum),
    );
    yield r'scope_id';
    yield serializers.serialize(
      object.scopeId,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(SellerCapabilityStatusEnum),
    );
    yield r'valid_from';
    yield serializers.serialize(
      object.validFrom,
      specifiedType: const FullType(DateTime),
    );
    yield r'valid_to';
    yield object.validTo == null ? null : serializers.serialize(
      object.validTo,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'approved_at';
    yield object.approvedAt == null ? null : serializers.serialize(
      object.approvedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'decision_reason';
    yield serializers.serialize(
      object.decisionReason,
      specifiedType: const FullType(String),
    );
    yield r'seller';
    yield serializers.serialize(
      object.seller,
      specifiedType: const FullType(String),
    );
    yield r'evidence';
    yield object.evidence == null ? null : serializers.serialize(
      object.evidence,
      specifiedType: const FullType.nullable(String),
    );
    yield r'approved_by';
    yield object.approvedBy == null ? null : serializers.serialize(
      object.approvedBy,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SellerCapability object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SellerCapabilityBuilder result,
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
        case r'scope_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ScopeTypeEnum),
          ) as ScopeTypeEnum;
          result.scopeType = valueDes;
          break;
        case r'scope_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.scopeId = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SellerCapabilityStatusEnum),
          ) as SellerCapabilityStatusEnum;
          result.status = valueDes;
          break;
        case r'valid_from':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.validFrom = valueDes;
          break;
        case r'valid_to':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.validTo = valueDes;
          break;
        case r'approved_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.approvedAt = valueDes;
          break;
        case r'decision_reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.decisionReason = valueDes;
          break;
        case r'seller':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.seller = valueDes;
          break;
        case r'evidence':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.evidence = valueDes;
          break;
        case r'approved_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.approvedBy = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SellerCapability deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SellerCapabilityBuilder();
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
