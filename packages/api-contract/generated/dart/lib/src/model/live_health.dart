//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/live_health_status_enum.dart';
import 'package:arayeshi_api/src/model/check_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'live_health.g.dart';

/// LiveHealth
///
/// Properties:
/// * [status]
/// * [service]
/// * [check]
@BuiltValue()
abstract class LiveHealth implements Built<LiveHealth, LiveHealthBuilder> {
  @BuiltValueField(wireName: r'status')
  LiveHealthStatusEnum get status;
  // enum statusEnum {  ok,  };

  @BuiltValueField(wireName: r'service')
  String get service;

  @BuiltValueField(wireName: r'check')
  CheckEnum get check;
  // enum checkEnum {  live,  };

  LiveHealth._();

  factory LiveHealth([void updates(LiveHealthBuilder b)]) = _$LiveHealth;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(LiveHealthBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<LiveHealth> get serializer => _$LiveHealthSerializer();
}

class _$LiveHealthSerializer implements PrimitiveSerializer<LiveHealth> {
  @override
  final Iterable<Type> types = const [LiveHealth, _$LiveHealth];

  @override
  final String wireName = r'LiveHealth';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    LiveHealth object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(LiveHealthStatusEnum),
    );
    yield r'service';
    yield serializers.serialize(
      object.service,
      specifiedType: const FullType(String),
    );
    yield r'check';
    yield serializers.serialize(
      object.check,
      specifiedType: const FullType(CheckEnum),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    LiveHealth object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required LiveHealthBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(LiveHealthStatusEnum),
          ) as LiveHealthStatusEnum;
          result.status = valueDes;
          break;
        case r'service':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.service = valueDes;
          break;
        case r'check':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(CheckEnum),
          ) as CheckEnum;
          result.check = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  LiveHealth deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = LiveHealthBuilder();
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
