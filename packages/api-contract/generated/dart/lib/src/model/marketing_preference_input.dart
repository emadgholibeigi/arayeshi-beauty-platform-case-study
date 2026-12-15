//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/marketing_channel_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'marketing_preference_input.g.dart';

/// MarketingPreferenceInput
///
/// Properties:
/// * [topic]
/// * [channel]
/// * [enabled]
/// * [frequencyCapPerWeek]
/// * [quietHours]
@BuiltValue()
abstract class MarketingPreferenceInput implements Built<MarketingPreferenceInput, MarketingPreferenceInputBuilder> {
  @BuiltValueField(wireName: r'topic')
  String get topic;

  @BuiltValueField(wireName: r'channel')
  MarketingChannelEnum get channel;
  // enum channelEnum {  in_app,  push,  email,  sms,  };

  @BuiltValueField(wireName: r'enabled')
  bool get enabled;

  @BuiltValueField(wireName: r'frequency_cap_per_week')
  int? get frequencyCapPerWeek;

  @BuiltValueField(wireName: r'quiet_hours')
  BuiltMap<String, JsonObject?>? get quietHours;

  MarketingPreferenceInput._();

  factory MarketingPreferenceInput([void updates(MarketingPreferenceInputBuilder b)]) = _$MarketingPreferenceInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(MarketingPreferenceInputBuilder b) => b
      ..frequencyCapPerWeek = 3;

  @BuiltValueSerializer(custom: true)
  static Serializer<MarketingPreferenceInput> get serializer => _$MarketingPreferenceInputSerializer();
}

class _$MarketingPreferenceInputSerializer implements PrimitiveSerializer<MarketingPreferenceInput> {
  @override
  final Iterable<Type> types = const [MarketingPreferenceInput, _$MarketingPreferenceInput];

  @override
  final String wireName = r'MarketingPreferenceInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    MarketingPreferenceInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'topic';
    yield serializers.serialize(
      object.topic,
      specifiedType: const FullType(String),
    );
    yield r'channel';
    yield serializers.serialize(
      object.channel,
      specifiedType: const FullType(MarketingChannelEnum),
    );
    yield r'enabled';
    yield serializers.serialize(
      object.enabled,
      specifiedType: const FullType(bool),
    );
    if (object.frequencyCapPerWeek != null) {
      yield r'frequency_cap_per_week';
      yield serializers.serialize(
        object.frequencyCapPerWeek,
        specifiedType: const FullType(int),
      );
    }
    if (object.quietHours != null) {
      yield r'quiet_hours';
      yield serializers.serialize(
        object.quietHours,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    MarketingPreferenceInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required MarketingPreferenceInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'topic':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.topic = valueDes;
          break;
        case r'channel':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(MarketingChannelEnum),
          ) as MarketingChannelEnum;
          result.channel = valueDes;
          break;
        case r'enabled':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.enabled = valueDes;
          break;
        case r'frequency_cap_per_week':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.frequencyCapPerWeek = valueDes;
          break;
        case r'quiet_hours':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.quietHours.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  MarketingPreferenceInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = MarketingPreferenceInputBuilder();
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
