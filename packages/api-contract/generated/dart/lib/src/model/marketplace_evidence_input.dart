//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/authenticity_evidence_source_url.dart';
import 'package:arayeshi_api/src/model/evidence_type_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'marketplace_evidence_input.g.dart';

/// MarketplaceEvidenceInput
///
/// Properties:
/// * [sellerId]
/// * [evidenceType]
/// * [uploadId]
/// * [sourceUrl]
/// * [invoiceReference]
/// * [validFrom]
/// * [validTo]
@BuiltValue()
abstract class MarketplaceEvidenceInput implements Built<MarketplaceEvidenceInput, MarketplaceEvidenceInputBuilder> {
  @BuiltValueField(wireName: r'seller_id')
  String get sellerId;

  @BuiltValueField(wireName: r'evidence_type')
  EvidenceTypeEnum get evidenceType;
  // enum evidenceTypeEnum {  authorization,  source_invoice,  distributor_contract,  sample_inspection,  };

  @BuiltValueField(wireName: r'upload_id')
  String? get uploadId;

  @BuiltValueField(wireName: r'source_url')
  AuthenticityEvidenceSourceUrl? get sourceUrl;

  @BuiltValueField(wireName: r'invoice_reference')
  String? get invoiceReference;

  @BuiltValueField(wireName: r'valid_from')
  DateTime get validFrom;

  @BuiltValueField(wireName: r'valid_to')
  DateTime? get validTo;

  MarketplaceEvidenceInput._();

  factory MarketplaceEvidenceInput([void updates(MarketplaceEvidenceInputBuilder b)]) = _$MarketplaceEvidenceInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(MarketplaceEvidenceInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<MarketplaceEvidenceInput> get serializer => _$MarketplaceEvidenceInputSerializer();
}

class _$MarketplaceEvidenceInputSerializer implements PrimitiveSerializer<MarketplaceEvidenceInput> {
  @override
  final Iterable<Type> types = const [MarketplaceEvidenceInput, _$MarketplaceEvidenceInput];

  @override
  final String wireName = r'MarketplaceEvidenceInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    MarketplaceEvidenceInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'seller_id';
    yield serializers.serialize(
      object.sellerId,
      specifiedType: const FullType(String),
    );
    yield r'evidence_type';
    yield serializers.serialize(
      object.evidenceType,
      specifiedType: const FullType(EvidenceTypeEnum),
    );
    if (object.uploadId != null) {
      yield r'upload_id';
      yield serializers.serialize(
        object.uploadId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.sourceUrl != null) {
      yield r'source_url';
      yield serializers.serialize(
        object.sourceUrl,
        specifiedType: const FullType(AuthenticityEvidenceSourceUrl),
      );
    }
    if (object.invoiceReference != null) {
      yield r'invoice_reference';
      yield serializers.serialize(
        object.invoiceReference,
        specifiedType: const FullType(String),
      );
    }
    yield r'valid_from';
    yield serializers.serialize(
      object.validFrom,
      specifiedType: const FullType(DateTime),
    );
    if (object.validTo != null) {
      yield r'valid_to';
      yield serializers.serialize(
        object.validTo,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    MarketplaceEvidenceInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required MarketplaceEvidenceInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'seller_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sellerId = valueDes;
          break;
        case r'evidence_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(EvidenceTypeEnum),
          ) as EvidenceTypeEnum;
          result.evidenceType = valueDes;
          break;
        case r'upload_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.uploadId = valueDes;
          break;
        case r'source_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(AuthenticityEvidenceSourceUrl),
          ) as AuthenticityEvidenceSourceUrl?;
          if (valueDes == null) continue;
          result.sourceUrl.replace(valueDes);
          break;
        case r'invoice_reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.invoiceReference = valueDes;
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
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  MarketplaceEvidenceInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = MarketplaceEvidenceInputBuilder();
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
