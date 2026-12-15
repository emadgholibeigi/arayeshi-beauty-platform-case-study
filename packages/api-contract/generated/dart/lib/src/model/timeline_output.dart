//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'timeline_output.g.dart';

/// TimelineOutput
///
/// Properties:
/// * [fromState]
/// * [to]
/// * [reason]
/// * [channel]
/// * [occurredAt]
@BuiltValue()
abstract class TimelineOutput implements Built<TimelineOutput, TimelineOutputBuilder> {
  @BuiltValueField(wireName: r'from_state')
  String get fromState;

  @BuiltValueField(wireName: r'to')
  String get to;

  @BuiltValueField(wireName: r'reason')
  String get reason;

  @BuiltValueField(wireName: r'channel')
  String get channel;

  @BuiltValueField(wireName: r'occurred_at')
  DateTime get occurredAt;

  TimelineOutput._();

  factory TimelineOutput([void updates(TimelineOutputBuilder b)]) = _$TimelineOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(TimelineOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<TimelineOutput> get serializer => _$TimelineOutputSerializer();
}

class _$TimelineOutputSerializer implements PrimitiveSerializer<TimelineOutput> {
  @override
  final Iterable<Type> types = const [TimelineOutput, _$TimelineOutput];

  @override
  final String wireName = r'TimelineOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    TimelineOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'from_state';
    yield serializers.serialize(
      object.fromState,
      specifiedType: const FullType(String),
    );
    yield r'to';
    yield serializers.serialize(
      object.to,
      specifiedType: const FullType(String),
    );
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
    yield r'channel';
    yield serializers.serialize(
      object.channel,
      specifiedType: const FullType(String),
    );
    yield r'occurred_at';
    yield serializers.serialize(
      object.occurredAt,
      specifiedType: const FullType(DateTime),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    TimelineOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required TimelineOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'from_state':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.fromState = valueDes;
          break;
        case r'to':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.to = valueDes;
          break;
        case r'reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reason = valueDes;
          break;
        case r'channel':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.channel = valueDes;
          break;
        case r'occurred_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.occurredAt = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  TimelineOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = TimelineOutputBuilder();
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
