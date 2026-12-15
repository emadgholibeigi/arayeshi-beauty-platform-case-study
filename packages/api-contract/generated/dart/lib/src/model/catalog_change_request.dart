//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/catalog_change_request_request_type_enum.dart';
import 'package:arayeshi_api/src/model/authenticity_evidence_source_url.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'catalog_change_request.g.dart';

/// CatalogChangeRequest
///
/// Properties:
/// * [requestType]
/// * [brandName]
/// * [productName]
/// * [externalSku]
/// * [barcode]
/// * [sourceUrl]
/// * [reason]
@BuiltValue()
abstract class CatalogChangeRequest implements Built<CatalogChangeRequest, CatalogChangeRequestBuilder> {
  @BuiltValueField(wireName: r'request_type')
  CatalogChangeRequestRequestTypeEnum get requestType;
  // enum requestTypeEnum {  brand,  sku,  };

  @BuiltValueField(wireName: r'brand_name')
  String get brandName;

  @BuiltValueField(wireName: r'product_name')
  String? get productName;

  @BuiltValueField(wireName: r'external_sku')
  String? get externalSku;

  @BuiltValueField(wireName: r'barcode')
  String? get barcode;

  @BuiltValueField(wireName: r'source_url')
  AuthenticityEvidenceSourceUrl? get sourceUrl;

  @BuiltValueField(wireName: r'reason')
  String get reason;

  CatalogChangeRequest._();

  factory CatalogChangeRequest([void updates(CatalogChangeRequestBuilder b)]) = _$CatalogChangeRequest;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CatalogChangeRequestBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CatalogChangeRequest> get serializer => _$CatalogChangeRequestSerializer();
}

class _$CatalogChangeRequestSerializer implements PrimitiveSerializer<CatalogChangeRequest> {
  @override
  final Iterable<Type> types = const [CatalogChangeRequest, _$CatalogChangeRequest];

  @override
  final String wireName = r'CatalogChangeRequest';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CatalogChangeRequest object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'request_type';
    yield serializers.serialize(
      object.requestType,
      specifiedType: const FullType(CatalogChangeRequestRequestTypeEnum),
    );
    yield r'brand_name';
    yield serializers.serialize(
      object.brandName,
      specifiedType: const FullType(String),
    );
    if (object.productName != null) {
      yield r'product_name';
      yield serializers.serialize(
        object.productName,
        specifiedType: const FullType(String),
      );
    }
    if (object.externalSku != null) {
      yield r'external_sku';
      yield serializers.serialize(
        object.externalSku,
        specifiedType: const FullType(String),
      );
    }
    if (object.barcode != null) {
      yield r'barcode';
      yield serializers.serialize(
        object.barcode,
        specifiedType: const FullType(String),
      );
    }
    if (object.sourceUrl != null) {
      yield r'source_url';
      yield serializers.serialize(
        object.sourceUrl,
        specifiedType: const FullType(AuthenticityEvidenceSourceUrl),
      );
    }
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CatalogChangeRequest object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CatalogChangeRequestBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'request_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(CatalogChangeRequestRequestTypeEnum),
          ) as CatalogChangeRequestRequestTypeEnum;
          result.requestType = valueDes;
          break;
        case r'brand_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.brandName = valueDes;
          break;
        case r'product_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.productName = valueDes;
          break;
        case r'external_sku':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.externalSku = valueDes;
          break;
        case r'barcode':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.barcode = valueDes;
          break;
        case r'source_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(AuthenticityEvidenceSourceUrl),
          ) as AuthenticityEvidenceSourceUrl?;
          if (valueDes == null) continue;
          result.sourceUrl.replace(valueDes);
          break;
        case r'reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reason = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CatalogChangeRequest deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CatalogChangeRequestBuilder();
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
