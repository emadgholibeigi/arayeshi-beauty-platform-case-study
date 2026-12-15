//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'sourcing_transition_input.g.dart';

/// SourcingTransitionInput
///
/// Properties:
/// * [toState]
/// * [publicNote]
/// * [internalNote]
/// * [reasonCode]
/// * [linkedSkuId]
@BuiltValue()
abstract class SourcingTransitionInput implements Built<SourcingTransitionInput, SourcingTransitionInputBuilder> {
  @BuiltValueField(wireName: r'to_state')
  String get toState;

  @BuiltValueField(wireName: r'public_note')
  String? get publicNote;

  @BuiltValueField(wireName: r'internal_note')
  String? get internalNote;

  @BuiltValueField(wireName: r'reason_code')
  String get reasonCode;

  @BuiltValueField(wireName: r'linked_sku_id')
  String? get linkedSkuId;

  SourcingTransitionInput._();

  factory SourcingTransitionInput([void updates(SourcingTransitionInputBuilder b)]) = _$SourcingTransitionInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SourcingTransitionInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SourcingTransitionInput> get serializer => _$SourcingTransitionInputSerializer();
}

class _$SourcingTransitionInputSerializer implements PrimitiveSerializer<SourcingTransitionInput> {
  @override
  final Iterable<Type> types = const [SourcingTransitionInput, _$SourcingTransitionInput];

  @override
  final String wireName = r'SourcingTransitionInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SourcingTransitionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'to_state';
    yield serializers.serialize(
      object.toState,
      specifiedType: const FullType(String),
    );
    if (object.publicNote != null) {
      yield r'public_note';
      yield serializers.serialize(
        object.publicNote,
        specifiedType: const FullType(String),
      );
    }
    if (object.internalNote != null) {
      yield r'internal_note';
      yield serializers.serialize(
        object.internalNote,
        specifiedType: const FullType(String),
      );
    }
    yield r'reason_code';
    yield serializers.serialize(
      object.reasonCode,
      specifiedType: const FullType(String),
    );
    if (object.linkedSkuId != null) {
      yield r'linked_sku_id';
      yield serializers.serialize(
        object.linkedSkuId,
        specifiedType: const FullType.nullable(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    SourcingTransitionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SourcingTransitionInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'to_state':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.toState = valueDes;
          break;
        case r'public_note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.publicNote = valueDes;
          break;
        case r'internal_note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.internalNote = valueDes;
          break;
        case r'reason_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reasonCode = valueDes;
          break;
        case r'linked_sku_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.linkedSkuId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SourcingTransitionInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SourcingTransitionInputBuilder();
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
