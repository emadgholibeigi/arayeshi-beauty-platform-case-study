//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/application_decision_decision_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'application_decision.g.dart';

/// ApplicationDecision
///
/// Properties:
/// * [decision]
/// * [reason]
/// * [correctiveAction]
@BuiltValue()
abstract class ApplicationDecision implements Built<ApplicationDecision, ApplicationDecisionBuilder> {
  @BuiltValueField(wireName: r'decision')
  ApplicationDecisionDecisionEnum get decision;
  // enum decisionEnum {  approve,  needs_info,  reject,  };

  @BuiltValueField(wireName: r'reason')
  String get reason;

  @BuiltValueField(wireName: r'corrective_action')
  String? get correctiveAction;

  ApplicationDecision._();

  factory ApplicationDecision([void updates(ApplicationDecisionBuilder b)]) = _$ApplicationDecision;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ApplicationDecisionBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ApplicationDecision> get serializer => _$ApplicationDecisionSerializer();
}

class _$ApplicationDecisionSerializer implements PrimitiveSerializer<ApplicationDecision> {
  @override
  final Iterable<Type> types = const [ApplicationDecision, _$ApplicationDecision];

  @override
  final String wireName = r'ApplicationDecision';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ApplicationDecision object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'decision';
    yield serializers.serialize(
      object.decision,
      specifiedType: const FullType(ApplicationDecisionDecisionEnum),
    );
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
    if (object.correctiveAction != null) {
      yield r'corrective_action';
      yield serializers.serialize(
        object.correctiveAction,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ApplicationDecision object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ApplicationDecisionBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'decision':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ApplicationDecisionDecisionEnum),
          ) as ApplicationDecisionDecisionEnum;
          result.decision = valueDes;
          break;
        case r'reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reason = valueDes;
          break;
        case r'corrective_action':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.correctiveAction = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ApplicationDecision deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ApplicationDecisionBuilder();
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
