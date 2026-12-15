//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/specialty_enum.dart';
import 'package:arayeshi_api/src/model/consultation_channel_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'consultation_input.g.dart';

/// ConsultationInput
///
/// Properties:
/// * [specialty]
/// * [channel]
/// * [startsAt]
/// * [consentReference]
@BuiltValue()
abstract class ConsultationInput implements Built<ConsultationInput, ConsultationInputBuilder> {
  @BuiltValueField(wireName: r'specialty')
  SpecialtyEnum get specialty;
  // enum specialtyEnum {  cosmetic_product,  skin_care,  hair_care,  authenticity,  };

  @BuiltValueField(wireName: r'channel')
  ConsultationChannelEnum get channel;
  // enum channelEnum {  chat,  voice,  video,  };

  @BuiltValueField(wireName: r'starts_at')
  DateTime get startsAt;

  @BuiltValueField(wireName: r'consent_reference')
  String get consentReference;

  ConsultationInput._();

  factory ConsultationInput([void updates(ConsultationInputBuilder b)]) = _$ConsultationInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ConsultationInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ConsultationInput> get serializer => _$ConsultationInputSerializer();
}

class _$ConsultationInputSerializer implements PrimitiveSerializer<ConsultationInput> {
  @override
  final Iterable<Type> types = const [ConsultationInput, _$ConsultationInput];

  @override
  final String wireName = r'ConsultationInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ConsultationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'specialty';
    yield serializers.serialize(
      object.specialty,
      specifiedType: const FullType(SpecialtyEnum),
    );
    yield r'channel';
    yield serializers.serialize(
      object.channel,
      specifiedType: const FullType(ConsultationChannelEnum),
    );
    yield r'starts_at';
    yield serializers.serialize(
      object.startsAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'consent_reference';
    yield serializers.serialize(
      object.consentReference,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ConsultationInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ConsultationInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'specialty':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SpecialtyEnum),
          ) as SpecialtyEnum;
          result.specialty = valueDes;
          break;
        case r'channel':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ConsultationChannelEnum),
          ) as ConsultationChannelEnum;
          result.channel = valueDes;
          break;
        case r'starts_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.startsAt = valueDes;
          break;
        case r'consent_reference':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.consentReference = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ConsultationInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ConsultationInputBuilder();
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
