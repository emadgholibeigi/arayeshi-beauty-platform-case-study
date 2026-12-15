//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'source_suspension_result.g.dart';

/// SourceSuspensionResult
///
/// Properties:
/// * [sourceId]
/// * [status]
/// * [affectedRevisions]
@BuiltValue()
abstract class SourceSuspensionResult implements Built<SourceSuspensionResult, SourceSuspensionResultBuilder> {
  @BuiltValueField(wireName: r'source_id')
  String get sourceId;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'affected_revisions')
  int get affectedRevisions;

  SourceSuspensionResult._();

  factory SourceSuspensionResult([void updates(SourceSuspensionResultBuilder b)]) = _$SourceSuspensionResult;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SourceSuspensionResultBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SourceSuspensionResult> get serializer => _$SourceSuspensionResultSerializer();
}

class _$SourceSuspensionResultSerializer implements PrimitiveSerializer<SourceSuspensionResult> {
  @override
  final Iterable<Type> types = const [SourceSuspensionResult, _$SourceSuspensionResult];

  @override
  final String wireName = r'SourceSuspensionResult';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SourceSuspensionResult object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'source_id';
    yield serializers.serialize(
      object.sourceId,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'affected_revisions';
    yield serializers.serialize(
      object.affectedRevisions,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SourceSuspensionResult object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SourceSuspensionResultBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'source_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sourceId = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'affected_revisions':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.affectedRevisions = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SourceSuspensionResult deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SourceSuspensionResultBuilder();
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
