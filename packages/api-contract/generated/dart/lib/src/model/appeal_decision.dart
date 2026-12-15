//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/appeal_decision_decision_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'appeal_decision.g.dart';

/// AppealDecision
///
/// Properties:
/// * [decision]
/// * [note]
@BuiltValue()
abstract class AppealDecision implements Built<AppealDecision, AppealDecisionBuilder> {
  @BuiltValueField(wireName: r'decision')
  AppealDecisionDecisionEnum get decision;
  // enum decisionEnum {  upheld,  overturned,  };

  @BuiltValueField(wireName: r'note')
  String get note;

  AppealDecision._();

  factory AppealDecision([void updates(AppealDecisionBuilder b)]) = _$AppealDecision;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AppealDecisionBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AppealDecision> get serializer => _$AppealDecisionSerializer();
}

class _$AppealDecisionSerializer implements PrimitiveSerializer<AppealDecision> {
  @override
  final Iterable<Type> types = const [AppealDecision, _$AppealDecision];

  @override
  final String wireName = r'AppealDecision';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AppealDecision object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'decision';
    yield serializers.serialize(
      object.decision,
      specifiedType: const FullType(AppealDecisionDecisionEnum),
    );
    yield r'note';
    yield serializers.serialize(
      object.note,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    AppealDecision object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AppealDecisionBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'decision':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(AppealDecisionDecisionEnum),
          ) as AppealDecisionDecisionEnum;
          result.decision = valueDes;
          break;
        case r'note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.note = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AppealDecision deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AppealDecisionBuilder();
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
