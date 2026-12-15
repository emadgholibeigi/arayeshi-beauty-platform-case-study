//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/accepted_document_purpose_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'accepted_document.g.dart';

/// AcceptedDocument
///
/// Properties:
/// * [purpose]
/// * [version]
/// * [contentHash]
@BuiltValue()
abstract class AcceptedDocument implements Built<AcceptedDocument, AcceptedDocumentBuilder> {
  @BuiltValueField(wireName: r'purpose')
  AcceptedDocumentPurposeEnum get purpose;
  // enum purposeEnum {  terms_of_sale,  privacy,  return_policy,  };

  @BuiltValueField(wireName: r'version')
  String get version;

  @BuiltValueField(wireName: r'content_hash')
  String get contentHash;

  AcceptedDocument._();

  factory AcceptedDocument([void updates(AcceptedDocumentBuilder b)]) = _$AcceptedDocument;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AcceptedDocumentBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AcceptedDocument> get serializer => _$AcceptedDocumentSerializer();
}

class _$AcceptedDocumentSerializer implements PrimitiveSerializer<AcceptedDocument> {
  @override
  final Iterable<Type> types = const [AcceptedDocument, _$AcceptedDocument];

  @override
  final String wireName = r'AcceptedDocument';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AcceptedDocument object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'purpose';
    yield serializers.serialize(
      object.purpose,
      specifiedType: const FullType(AcceptedDocumentPurposeEnum),
    );
    yield r'version';
    yield serializers.serialize(
      object.version,
      specifiedType: const FullType(String),
    );
    yield r'content_hash';
    yield serializers.serialize(
      object.contentHash,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    AcceptedDocument object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AcceptedDocumentBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'purpose':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(AcceptedDocumentPurposeEnum),
          ) as AcceptedDocumentPurposeEnum;
          result.purpose = valueDes;
          break;
        case r'version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.version = valueDes;
          break;
        case r'content_hash':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.contentHash = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AcceptedDocument deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AcceptedDocumentBuilder();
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
