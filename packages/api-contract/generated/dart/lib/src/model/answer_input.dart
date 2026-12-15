//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/identity_label_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'answer_input.g.dart';

/// AnswerInput
///
/// Properties:
/// * [identityLabel]
/// * [sellerId]
/// * [body]
/// * [citations]
@BuiltValue()
abstract class AnswerInput implements Built<AnswerInput, AnswerInputBuilder> {
  @BuiltValueField(wireName: r'identity_label')
  IdentityLabelEnum get identityLabel;
  // enum identityLabelEnum {  customer,  seller,  expert,  };

  @BuiltValueField(wireName: r'seller_id')
  String? get sellerId;

  @BuiltValueField(wireName: r'body')
  String get body;

  @BuiltValueField(wireName: r'citations')
  BuiltList<BuiltMap<String, JsonObject?>>? get citations;

  AnswerInput._();

  factory AnswerInput([void updates(AnswerInputBuilder b)]) = _$AnswerInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AnswerInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AnswerInput> get serializer => _$AnswerInputSerializer();
}

class _$AnswerInputSerializer implements PrimitiveSerializer<AnswerInput> {
  @override
  final Iterable<Type> types = const [AnswerInput, _$AnswerInput];

  @override
  final String wireName = r'AnswerInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AnswerInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'identity_label';
    yield serializers.serialize(
      object.identityLabel,
      specifiedType: const FullType(IdentityLabelEnum),
    );
    if (object.sellerId != null) {
      yield r'seller_id';
      yield serializers.serialize(
        object.sellerId,
        specifiedType: const FullType.nullable(String),
      );
    }
    yield r'body';
    yield serializers.serialize(
      object.body,
      specifiedType: const FullType(String),
    );
    if (object.citations != null) {
      yield r'citations';
      yield serializers.serialize(
        object.citations,
        specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    AnswerInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AnswerInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'identity_label':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(IdentityLabelEnum),
          ) as IdentityLabelEnum;
          result.identityLabel = valueDes;
          break;
        case r'seller_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.sellerId = valueDes;
          break;
        case r'body':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.body = valueDes;
          break;
        case r'citations':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>?;
          if (valueDes == null) continue;
          result.citations.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AnswerInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AnswerInputBuilder();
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
