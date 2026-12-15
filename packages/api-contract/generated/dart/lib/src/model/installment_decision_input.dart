//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/installment_decision_input_decision_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'installment_decision_input.g.dart';

/// InstallmentDecisionInput
///
/// Properties:
/// * [decision]
/// * [approvedLimitMinor]
/// * [reasonCodes]
/// * [rationale]
/// * [mfaVerified]
@BuiltValue()
abstract class InstallmentDecisionInput implements Built<InstallmentDecisionInput, InstallmentDecisionInputBuilder> {
  @BuiltValueField(wireName: r'decision')
  InstallmentDecisionInputDecisionEnum get decision;
  // enum decisionEnum {  approved,  rejected,  };

  @BuiltValueField(wireName: r'approved_limit_minor')
  int? get approvedLimitMinor;

  @BuiltValueField(wireName: r'reason_codes')
  BuiltList<String> get reasonCodes;

  @BuiltValueField(wireName: r'rationale')
  String get rationale;

  @BuiltValueField(wireName: r'mfa_verified')
  bool get mfaVerified;

  InstallmentDecisionInput._();

  factory InstallmentDecisionInput([void updates(InstallmentDecisionInputBuilder b)]) = _$InstallmentDecisionInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(InstallmentDecisionInputBuilder b) => b
      ..approvedLimitMinor = 0;

  @BuiltValueSerializer(custom: true)
  static Serializer<InstallmentDecisionInput> get serializer => _$InstallmentDecisionInputSerializer();
}

class _$InstallmentDecisionInputSerializer implements PrimitiveSerializer<InstallmentDecisionInput> {
  @override
  final Iterable<Type> types = const [InstallmentDecisionInput, _$InstallmentDecisionInput];

  @override
  final String wireName = r'InstallmentDecisionInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    InstallmentDecisionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'decision';
    yield serializers.serialize(
      object.decision,
      specifiedType: const FullType(InstallmentDecisionInputDecisionEnum),
    );
    if (object.approvedLimitMinor != null) {
      yield r'approved_limit_minor';
      yield serializers.serialize(
        object.approvedLimitMinor,
        specifiedType: const FullType(int),
      );
    }
    yield r'reason_codes';
    yield serializers.serialize(
      object.reasonCodes,
      specifiedType: const FullType(BuiltList, [FullType(String)]),
    );
    yield r'rationale';
    yield serializers.serialize(
      object.rationale,
      specifiedType: const FullType(String),
    );
    yield r'mfa_verified';
    yield serializers.serialize(
      object.mfaVerified,
      specifiedType: const FullType(bool),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    InstallmentDecisionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required InstallmentDecisionInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'decision':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(InstallmentDecisionInputDecisionEnum),
          ) as InstallmentDecisionInputDecisionEnum;
          result.decision = valueDes;
          break;
        case r'approved_limit_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.approvedLimitMinor = valueDes;
          break;
        case r'reason_codes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(String)]),
          ) as BuiltList<String>;
          result.reasonCodes.replace(valueDes);
          break;
        case r'rationale':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.rationale = valueDes;
          break;
        case r'mfa_verified':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.mfaVerified = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  InstallmentDecisionInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = InstallmentDecisionInputBuilder();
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
