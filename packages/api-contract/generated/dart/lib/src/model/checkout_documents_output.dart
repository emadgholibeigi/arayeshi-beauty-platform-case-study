//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/checkout_document_output.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'checkout_documents_output.g.dart';

/// CheckoutDocumentsOutput
///
/// Properties:
/// * [documents]
@BuiltValue()
abstract class CheckoutDocumentsOutput implements Built<CheckoutDocumentsOutput, CheckoutDocumentsOutputBuilder> {
  @BuiltValueField(wireName: r'documents')
  BuiltList<CheckoutDocumentOutput> get documents;

  CheckoutDocumentsOutput._();

  factory CheckoutDocumentsOutput([void updates(CheckoutDocumentsOutputBuilder b)]) = _$CheckoutDocumentsOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CheckoutDocumentsOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CheckoutDocumentsOutput> get serializer => _$CheckoutDocumentsOutputSerializer();
}

class _$CheckoutDocumentsOutputSerializer implements PrimitiveSerializer<CheckoutDocumentsOutput> {
  @override
  final Iterable<Type> types = const [CheckoutDocumentsOutput, _$CheckoutDocumentsOutput];

  @override
  final String wireName = r'CheckoutDocumentsOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CheckoutDocumentsOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'documents';
    yield serializers.serialize(
      object.documents,
      specifiedType: const FullType(BuiltList, [FullType(CheckoutDocumentOutput)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CheckoutDocumentsOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CheckoutDocumentsOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'documents':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(CheckoutDocumentOutput)]),
          ) as BuiltList<CheckoutDocumentOutput>;
          result.documents.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CheckoutDocumentsOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CheckoutDocumentsOutputBuilder();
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
