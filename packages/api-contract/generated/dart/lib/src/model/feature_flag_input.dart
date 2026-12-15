//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'feature_flag_input.g.dart';

/// FeatureFlagInput
///
/// Properties:
/// * [enabled]
/// * [rules]
/// * [killSwitch]
/// * [reason]
@BuiltValue()
abstract class FeatureFlagInput implements Built<FeatureFlagInput, FeatureFlagInputBuilder> {
  @BuiltValueField(wireName: r'enabled')
  bool get enabled;

  @BuiltValueField(wireName: r'rules')
  BuiltMap<String, JsonObject?>? get rules;

  @BuiltValueField(wireName: r'kill_switch')
  bool? get killSwitch;

  @BuiltValueField(wireName: r'reason')
  String get reason;

  FeatureFlagInput._();

  factory FeatureFlagInput([void updates(FeatureFlagInputBuilder b)]) = _$FeatureFlagInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(FeatureFlagInputBuilder b) => b
      ..killSwitch = false;

  @BuiltValueSerializer(custom: true)
  static Serializer<FeatureFlagInput> get serializer => _$FeatureFlagInputSerializer();
}

class _$FeatureFlagInputSerializer implements PrimitiveSerializer<FeatureFlagInput> {
  @override
  final Iterable<Type> types = const [FeatureFlagInput, _$FeatureFlagInput];

  @override
  final String wireName = r'FeatureFlagInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    FeatureFlagInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'enabled';
    yield serializers.serialize(
      object.enabled,
      specifiedType: const FullType(bool),
    );
    if (object.rules != null) {
      yield r'rules';
      yield serializers.serialize(
        object.rules,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
    if (object.killSwitch != null) {
      yield r'kill_switch';
      yield serializers.serialize(
        object.killSwitch,
        specifiedType: const FullType(bool),
      );
    }
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    FeatureFlagInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required FeatureFlagInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'enabled':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.enabled = valueDes;
          break;
        case r'rules':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.rules.replace(valueDes);
          break;
        case r'kill_switch':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.killSwitch = valueDes;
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
  FeatureFlagInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = FeatureFlagInputBuilder();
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
