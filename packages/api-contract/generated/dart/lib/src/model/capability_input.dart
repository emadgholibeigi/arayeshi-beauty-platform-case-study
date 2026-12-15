//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/scope_type_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'capability_input.g.dart';

/// CapabilityInput
///
/// Properties:
/// * [scopeType]
/// * [scopeId]
/// * [evidenceId]
/// * [validTo]
/// * [reason]
@BuiltValue()
abstract class CapabilityInput implements Built<CapabilityInput, CapabilityInputBuilder> {
  @BuiltValueField(wireName: r'scope_type')
  ScopeTypeEnum get scopeType;
  // enum scopeTypeEnum {  brand,  category,  sku,  };

  @BuiltValueField(wireName: r'scope_id')
  String get scopeId;

  @BuiltValueField(wireName: r'evidence_id')
  String get evidenceId;

  @BuiltValueField(wireName: r'valid_to')
  DateTime get validTo;

  @BuiltValueField(wireName: r'reason')
  String get reason;

  CapabilityInput._();

  factory CapabilityInput([void updates(CapabilityInputBuilder b)]) = _$CapabilityInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CapabilityInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CapabilityInput> get serializer => _$CapabilityInputSerializer();
}

class _$CapabilityInputSerializer implements PrimitiveSerializer<CapabilityInput> {
  @override
  final Iterable<Type> types = const [CapabilityInput, _$CapabilityInput];

  @override
  final String wireName = r'CapabilityInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CapabilityInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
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
    yield r'evidence_id';
    yield serializers.serialize(
      object.evidenceId,
      specifiedType: const FullType(String),
    );
    yield r'valid_to';
    yield serializers.serialize(
      object.validTo,
      specifiedType: const FullType(DateTime),
    );
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CapabilityInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CapabilityInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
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
        case r'evidence_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.evidenceId = valueDes;
          break;
        case r'valid_to':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.validTo = valueDes;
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
  CapabilityInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CapabilityInputBuilder();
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
