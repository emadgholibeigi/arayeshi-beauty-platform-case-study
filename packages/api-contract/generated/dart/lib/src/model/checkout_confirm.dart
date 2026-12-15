//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/accepted_document.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'checkout_confirm.g.dart';

/// CheckoutConfirm
///
/// Properties:
/// * [acceptedDocuments]
@BuiltValue()
abstract class CheckoutConfirm implements Built<CheckoutConfirm, CheckoutConfirmBuilder> {
  @BuiltValueField(wireName: r'accepted_documents')
  BuiltList<AcceptedDocument> get acceptedDocuments;

  CheckoutConfirm._();

  factory CheckoutConfirm([void updates(CheckoutConfirmBuilder b)]) = _$CheckoutConfirm;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CheckoutConfirmBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CheckoutConfirm> get serializer => _$CheckoutConfirmSerializer();
}

class _$CheckoutConfirmSerializer implements PrimitiveSerializer<CheckoutConfirm> {
  @override
  final Iterable<Type> types = const [CheckoutConfirm, _$CheckoutConfirm];

  @override
  final String wireName = r'CheckoutConfirm';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CheckoutConfirm object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'accepted_documents';
    yield serializers.serialize(
      object.acceptedDocuments,
      specifiedType: const FullType(BuiltList, [FullType(AcceptedDocument)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CheckoutConfirm object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CheckoutConfirmBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'accepted_documents':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(AcceptedDocument)]),
          ) as BuiltList<AcceptedDocument>;
          result.acceptedDocuments.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CheckoutConfirm deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CheckoutConfirmBuilder();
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
