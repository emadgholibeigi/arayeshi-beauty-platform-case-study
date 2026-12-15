//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'risk_appeal_input.g.dart';

/// RiskAppealInput
///
/// Properties:
/// * [statement]
/// * [evidence]
@BuiltValue()
abstract class RiskAppealInput implements Built<RiskAppealInput, RiskAppealInputBuilder> {
  @BuiltValueField(wireName: r'statement')
  String get statement;

  @BuiltValueField(wireName: r'evidence')
  BuiltList<BuiltMap<String, JsonObject?>>? get evidence;

  RiskAppealInput._();

  factory RiskAppealInput([void updates(RiskAppealInputBuilder b)]) = _$RiskAppealInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(RiskAppealInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<RiskAppealInput> get serializer => _$RiskAppealInputSerializer();
}

class _$RiskAppealInputSerializer implements PrimitiveSerializer<RiskAppealInput> {
  @override
  final Iterable<Type> types = const [RiskAppealInput, _$RiskAppealInput];

  @override
  final String wireName = r'RiskAppealInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    RiskAppealInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'statement';
    yield serializers.serialize(
      object.statement,
      specifiedType: const FullType(String),
    );
    if (object.evidence != null) {
      yield r'evidence';
      yield serializers.serialize(
        object.evidence,
        specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    RiskAppealInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required RiskAppealInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'statement':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.statement = valueDes;
          break;
        case r'evidence':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>?;
          if (valueDes == null) continue;
          result.evidence.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  RiskAppealInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = RiskAppealInputBuilder();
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
