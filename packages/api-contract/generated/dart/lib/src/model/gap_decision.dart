//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/gap_decision_status_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'gap_decision.g.dart';

/// GapDecision
///
/// Properties:
/// * [status]
/// * [resolution]
@BuiltValue()
abstract class GapDecision implements Built<GapDecision, GapDecisionBuilder> {
  @BuiltValueField(wireName: r'status')
  GapDecisionStatusEnum get status;
  // enum statusEnum {  triaged,  resolved,  rejected,  };

  @BuiltValueField(wireName: r'resolution')
  String get resolution;

  GapDecision._();

  factory GapDecision([void updates(GapDecisionBuilder b)]) = _$GapDecision;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(GapDecisionBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<GapDecision> get serializer => _$GapDecisionSerializer();
}

class _$GapDecisionSerializer implements PrimitiveSerializer<GapDecision> {
  @override
  final Iterable<Type> types = const [GapDecision, _$GapDecision];

  @override
  final String wireName = r'GapDecision';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    GapDecision object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(GapDecisionStatusEnum),
    );
    yield r'resolution';
    yield serializers.serialize(
      object.resolution,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    GapDecision object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required GapDecisionBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(GapDecisionStatusEnum),
          ) as GapDecisionStatusEnum;
          result.status = valueDes;
          break;
        case r'resolution':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.resolution = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  GapDecision deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = GapDecisionBuilder();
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
