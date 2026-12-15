//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/marketing_channel_enum.dart';
import 'package:arayeshi_api/src/model/care_reminder_input_kind_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'care_reminder_input.g.dart';

/// CareReminderInput
///
/// Properties:
/// * [consentId]
/// * [kind]
/// * [schedule]
/// * [channel]
/// * [routineId]
/// * [skuId]
@BuiltValue()
abstract class CareReminderInput implements Built<CareReminderInput, CareReminderInputBuilder> {
  @BuiltValueField(wireName: r'consent_id')
  String get consentId;

  @BuiltValueField(wireName: r'kind')
  CareReminderInputKindEnum get kind;
  // enum kindEnum {  morning,  evening,  replenishment,  patch_test,  };

  @BuiltValueField(wireName: r'schedule')
  BuiltMap<String, JsonObject?> get schedule;

  @BuiltValueField(wireName: r'channel')
  MarketingChannelEnum get channel;
  // enum channelEnum {  in_app,  push,  email,  sms,  };

  @BuiltValueField(wireName: r'routine_id')
  String? get routineId;

  @BuiltValueField(wireName: r'sku_id')
  String? get skuId;

  CareReminderInput._();

  factory CareReminderInput([void updates(CareReminderInputBuilder b)]) = _$CareReminderInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(CareReminderInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<CareReminderInput> get serializer => _$CareReminderInputSerializer();
}

class _$CareReminderInputSerializer implements PrimitiveSerializer<CareReminderInput> {
  @override
  final Iterable<Type> types = const [CareReminderInput, _$CareReminderInput];

  @override
  final String wireName = r'CareReminderInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    CareReminderInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'consent_id';
    yield serializers.serialize(
      object.consentId,
      specifiedType: const FullType(String),
    );
    yield r'kind';
    yield serializers.serialize(
      object.kind,
      specifiedType: const FullType(CareReminderInputKindEnum),
    );
    yield r'schedule';
    yield serializers.serialize(
      object.schedule,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
    yield r'channel';
    yield serializers.serialize(
      object.channel,
      specifiedType: const FullType(MarketingChannelEnum),
    );
    if (object.routineId != null) {
      yield r'routine_id';
      yield serializers.serialize(
        object.routineId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.skuId != null) {
      yield r'sku_id';
      yield serializers.serialize(
        object.skuId,
        specifiedType: const FullType.nullable(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    CareReminderInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required CareReminderInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'consent_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.consentId = valueDes;
          break;
        case r'kind':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(CareReminderInputKindEnum),
          ) as CareReminderInputKindEnum;
          result.kind = valueDes;
          break;
        case r'schedule':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.schedule.replace(valueDes);
          break;
        case r'channel':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(MarketingChannelEnum),
          ) as MarketingChannelEnum;
          result.channel = valueDes;
          break;
        case r'routine_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.routineId = valueDes;
          break;
        case r'sku_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.skuId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  CareReminderInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = CareReminderInputBuilder();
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
