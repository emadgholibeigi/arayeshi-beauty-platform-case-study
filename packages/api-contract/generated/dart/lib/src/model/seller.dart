//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/legal_type_enum.dart';
import 'package:arayeshi_api/src/model/risk_tier_enum.dart';
import 'package:arayeshi_api/src/model/seller_status_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller.g.dart';

/// Seller
///
/// Properties:
/// * [id]
/// * [displayName]
/// * [slug]
/// * [legalType]
/// * [registrationCountry]
/// * [status]
/// * [riskTier]
/// * [commissionBps]
/// * [authenticityScore]
/// * [serviceScore]
/// * [approvedAt]
/// * [validUntil]
/// * [suspensionReason]
@BuiltValue()
abstract class Seller implements Built<Seller, SellerBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'display_name')
  String get displayName;

  @BuiltValueField(wireName: r'slug')
  String get slug;

  @BuiltValueField(wireName: r'legal_type')
  LegalTypeEnum get legalType;
  // enum legalTypeEnum {  individual,  company,  };

  @BuiltValueField(wireName: r'registration_country')
  String get registrationCountry;

  @BuiltValueField(wireName: r'status')
  SellerStatusEnum get status;
  // enum statusEnum {  approved,  suspended,  revalidation_due,  terminated,  };

  @BuiltValueField(wireName: r'risk_tier')
  RiskTierEnum get riskTier;
  // enum riskTierEnum {  low,  medium,  high,  critical,  };

  @BuiltValueField(wireName: r'commission_bps')
  int get commissionBps;

  @BuiltValueField(wireName: r'authenticity_score')
  double get authenticityScore;

  @BuiltValueField(wireName: r'service_score')
  double get serviceScore;

  @BuiltValueField(wireName: r'approved_at')
  DateTime get approvedAt;

  @BuiltValueField(wireName: r'valid_until')
  DateTime? get validUntil;

  @BuiltValueField(wireName: r'suspension_reason')
  String get suspensionReason;

  Seller._();

  factory Seller([void updates(SellerBuilder b)]) = _$Seller;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SellerBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<Seller> get serializer => _$SellerSerializer();
}

class _$SellerSerializer implements PrimitiveSerializer<Seller> {
  @override
  final Iterable<Type> types = const [Seller, _$Seller];

  @override
  final String wireName = r'Seller';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    Seller object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'display_name';
    yield serializers.serialize(
      object.displayName,
      specifiedType: const FullType(String),
    );
    yield r'slug';
    yield serializers.serialize(
      object.slug,
      specifiedType: const FullType(String),
    );
    yield r'legal_type';
    yield serializers.serialize(
      object.legalType,
      specifiedType: const FullType(LegalTypeEnum),
    );
    yield r'registration_country';
    yield serializers.serialize(
      object.registrationCountry,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(SellerStatusEnum),
    );
    yield r'risk_tier';
    yield serializers.serialize(
      object.riskTier,
      specifiedType: const FullType(RiskTierEnum),
    );
    yield r'commission_bps';
    yield serializers.serialize(
      object.commissionBps,
      specifiedType: const FullType(int),
    );
    yield r'authenticity_score';
    yield serializers.serialize(
      object.authenticityScore,
      specifiedType: const FullType(double),
    );
    yield r'service_score';
    yield serializers.serialize(
      object.serviceScore,
      specifiedType: const FullType(double),
    );
    yield r'approved_at';
    yield serializers.serialize(
      object.approvedAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'valid_until';
    yield object.validUntil == null ? null : serializers.serialize(
      object.validUntil,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'suspension_reason';
    yield serializers.serialize(
      object.suspensionReason,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    Seller object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SellerBuilder result,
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
        case r'display_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.displayName = valueDes;
          break;
        case r'slug':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.slug = valueDes;
          break;
        case r'legal_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(LegalTypeEnum),
          ) as LegalTypeEnum;
          result.legalType = valueDes;
          break;
        case r'registration_country':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.registrationCountry = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SellerStatusEnum),
          ) as SellerStatusEnum;
          result.status = valueDes;
          break;
        case r'risk_tier':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(RiskTierEnum),
          ) as RiskTierEnum;
          result.riskTier = valueDes;
          break;
        case r'commission_bps':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.commissionBps = valueDes;
          break;
        case r'authenticity_score':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(double),
          ) as double;
          result.authenticityScore = valueDes;
          break;
        case r'service_score':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(double),
          ) as double;
          result.serviceScore = valueDes;
          break;
        case r'approved_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.approvedAt = valueDes;
          break;
        case r'valid_until':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.validUntil = valueDes;
          break;
        case r'suspension_reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.suspensionReason = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  Seller deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SellerBuilder();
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
