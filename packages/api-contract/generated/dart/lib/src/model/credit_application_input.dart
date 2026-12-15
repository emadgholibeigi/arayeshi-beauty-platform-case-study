//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'credit_application_input.g.dart';

/// CreditApplicationInput
///
/// Properties:
/// * [providerId]
/// * [requestedLimitMinor]
/// * [consentReference]
@BuiltValue()
abstract class CreditApplicationInput implements Built<CreditApplicationInput, CreditApplicationInputBuilder> {
  @BuiltValueField(wireName: r'provider_id')
  String get providerId;

  @BuiltValueField(wireName: r'requested_limit_minor')
  int get requestedLimitMinor;

  @BuiltValueField(wireName: r'consent_reference')
  String get consentReference;

  CreditApplicationInput._();

  factory CreditApplicationInput([void updates(CreditApplicationInputBuilder b)]) = _$CreditApplicationInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CreditApplicationInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CreditApplicationInput> get serializer => _$CreditApplicationInputSerializer();
}

class _$CreditApplicationInputSerializer implements PrimitiveSerializer<CreditApplicationInput> {
  @override
  final Iterable<Type> types = const [CreditApplicationInput, _$CreditApplicationInput];

  @override
  final String wireName = r'CreditApplicationInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CreditApplicationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'provider_id';
    yield serializers.serialize(
      object.providerId,
      specifiedType: const FullType(String),
    );
    yield r'requested_limit_minor';
    yield serializers.serialize(
      object.requestedLimitMinor,
      specifiedType: const FullType(int),
    );
    yield r'consent_reference';
    yield serializers.serialize(
      object.consentReference,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    CreditApplicationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CreditApplicationInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'provider_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.providerId = valueDes;
          break;
        case r'requested_limit_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.requestedLimitMinor = valueDes;
          break;
        case r'consent_reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.consentReference = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CreditApplicationInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CreditApplicationInputBuilder();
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
