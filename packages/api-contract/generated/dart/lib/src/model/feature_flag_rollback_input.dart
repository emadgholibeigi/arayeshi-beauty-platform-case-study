//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'feature_flag_rollback_input.g.dart';

/// FeatureFlagRollbackInput
///
/// Properties:
/// * [revisionId]
/// * [reason]
@BuiltValue()
abstract class FeatureFlagRollbackInput implements Built<FeatureFlagRollbackInput, FeatureFlagRollbackInputBuilder> {
  @BuiltValueField(wireName: r'revision_id')
  String get revisionId;

  @BuiltValueField(wireName: r'reason')
  String get reason;

  FeatureFlagRollbackInput._();

  factory FeatureFlagRollbackInput([void updates(FeatureFlagRollbackInputBuilder b)]) = _$FeatureFlagRollbackInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(FeatureFlagRollbackInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<FeatureFlagRollbackInput> get serializer => _$FeatureFlagRollbackInputSerializer();
}

class _$FeatureFlagRollbackInputSerializer implements PrimitiveSerializer<FeatureFlagRollbackInput> {
  @override
  final Iterable<Type> types = const [FeatureFlagRollbackInput, _$FeatureFlagRollbackInput];

  @override
  final String wireName = r'FeatureFlagRollbackInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    FeatureFlagRollbackInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'revision_id';
    yield serializers.serialize(
      object.revisionId,
      specifiedType: const FullType(String),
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
    FeatureFlagRollbackInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required FeatureFlagRollbackInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'revision_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.revisionId = valueDes;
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
  FeatureFlagRollbackInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = FeatureFlagRollbackInputBuilder();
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
