//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/document_type_enum.dart';
import 'package:arayeshi_api/src/model/date.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'application_document_input.g.dart';

/// ApplicationDocumentInput
///
/// Properties:
/// * [uploadId]
/// * [documentType]
/// * [issuer]
/// * [reference]
/// * [issuedAt]
/// * [expiresAt]
@BuiltValue()
abstract class ApplicationDocumentInput implements Built<ApplicationDocumentInput, ApplicationDocumentInputBuilder> {
  @BuiltValueField(wireName: r'upload_id')
  String get uploadId;

  @BuiltValueField(wireName: r'document_type')
  DocumentTypeEnum get documentType;
  // enum documentTypeEnum {  identity,  registration,  tax,  bank,  beneficial_owner,  source_of_goods,  authorization,  warehouse,  };

  @BuiltValueField(wireName: r'issuer')
  String? get issuer;

  @BuiltValueField(wireName: r'reference')
  String? get reference;

  @BuiltValueField(wireName: r'issued_at')
  Date? get issuedAt;

  @BuiltValueField(wireName: r'expires_at')
  Date? get expiresAt;

  ApplicationDocumentInput._();

  factory ApplicationDocumentInput([void updates(ApplicationDocumentInputBuilder b)]) = _$ApplicationDocumentInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ApplicationDocumentInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ApplicationDocumentInput> get serializer => _$ApplicationDocumentInputSerializer();
}

class _$ApplicationDocumentInputSerializer implements PrimitiveSerializer<ApplicationDocumentInput> {
  @override
  final Iterable<Type> types = const [ApplicationDocumentInput, _$ApplicationDocumentInput];

  @override
  final String wireName = r'ApplicationDocumentInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ApplicationDocumentInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'upload_id';
    yield serializers.serialize(
      object.uploadId,
      specifiedType: const FullType(String),
    );
    yield r'document_type';
    yield serializers.serialize(
      object.documentType,
      specifiedType: const FullType(DocumentTypeEnum),
    );
    if (object.issuer != null) {
      yield r'issuer';
      yield serializers.serialize(
        object.issuer,
        specifiedType: const FullType(String),
      );
    }
    if (object.reference != null) {
      yield r'reference';
      yield serializers.serialize(
        object.reference,
        specifiedType: const FullType(String),
      );
    }
    if (object.issuedAt != null) {
      yield r'issued_at';
      yield serializers.serialize(
        object.issuedAt,
        specifiedType: const FullType.nullable(Date),
      );
    }
    if (object.expiresAt != null) {
      yield r'expires_at';
      yield serializers.serialize(
        object.expiresAt,
        specifiedType: const FullType.nullable(Date),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ApplicationDocumentInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ApplicationDocumentInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'upload_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.uploadId = valueDes;
          break;
        case r'document_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DocumentTypeEnum),
          ) as DocumentTypeEnum;
          result.documentType = valueDes;
          break;
        case r'issuer':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.issuer = valueDes;
          break;
        case r'reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.reference = valueDes;
          break;
        case r'issued_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(Date),
          ) as Date?;
          if (valueDes == null) continue;
          result.issuedAt = valueDes;
          break;
        case r'expires_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(Date),
          ) as Date?;
          if (valueDes == null) continue;
          result.expiresAt = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ApplicationDocumentInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ApplicationDocumentInputBuilder();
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
