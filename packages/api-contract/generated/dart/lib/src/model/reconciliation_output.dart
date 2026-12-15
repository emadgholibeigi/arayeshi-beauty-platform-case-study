//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'reconciliation_output.g.dart';

/// ReconciliationOutput
///
/// Properties:
/// * [id]
/// * [status]
/// * [expectedCount]
/// * [matchedCount]
/// * [varianceCount]
@BuiltValue()
abstract class ReconciliationOutput implements Built<ReconciliationOutput, ReconciliationOutputBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'expected_count')
  int get expectedCount;

  @BuiltValueField(wireName: r'matched_count')
  int get matchedCount;

  @BuiltValueField(wireName: r'variance_count')
  int get varianceCount;

  ReconciliationOutput._();

  factory ReconciliationOutput([void updates(ReconciliationOutputBuilder b)]) = _$ReconciliationOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReconciliationOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReconciliationOutput> get serializer => _$ReconciliationOutputSerializer();
}

class _$ReconciliationOutputSerializer implements PrimitiveSerializer<ReconciliationOutput> {
  @override
  final Iterable<Type> types = const [ReconciliationOutput, _$ReconciliationOutput];

  @override
  final String wireName = r'ReconciliationOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReconciliationOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'expected_count';
    yield serializers.serialize(
      object.expectedCount,
      specifiedType: const FullType(int),
    );
    yield r'matched_count';
    yield serializers.serialize(
      object.matchedCount,
      specifiedType: const FullType(int),
    );
    yield r'variance_count';
    yield serializers.serialize(
      object.varianceCount,
      specifiedType: const FullType(int),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ReconciliationOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReconciliationOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.id = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'expected_count':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.expectedCount = valueDes;
          break;
        case r'matched_count':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.matchedCount = valueDes;
          break;
        case r'variance_count':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.varianceCount = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ReconciliationOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReconciliationOutputBuilder();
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
