//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'suspend.g.dart';

/// Suspend
///
/// Properties:
/// * [reason]
@BuiltValue()
abstract class Suspend implements Built<Suspend, SuspendBuilder> {
  @BuiltValueField(wireName: r'reason')
  String get reason;

  Suspend._();

  factory Suspend([void updates(SuspendBuilder b)]) = _$Suspend;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SuspendBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<Suspend> get serializer => _$SuspendSerializer();
}

class _$SuspendSerializer implements PrimitiveSerializer<Suspend> {
  @override
  final Iterable<Type> types = const [Suspend, _$Suspend];

  @override
  final String wireName = r'Suspend';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    Suspend object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    Suspend object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SuspendBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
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
  Suspend deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SuspendBuilder();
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
