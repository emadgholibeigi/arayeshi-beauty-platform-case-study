//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'beauty_profile.g.dart';

/// BeautyProfile
///
/// Properties:
/// * [consentId]
/// * [selfReportedData]
@BuiltValue()
abstract class BeautyProfile implements Built<BeautyProfile, BeautyProfileBuilder> {
  @BuiltValueField(wireName: r'consent_id')
  String get consentId;

  @BuiltValueField(wireName: r'self_reported_data')
  BuiltMap<String, JsonObject?> get selfReportedData;

  BeautyProfile._();

  factory BeautyProfile([void updates(BeautyProfileBuilder b)]) = _$BeautyProfile;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(BeautyProfileBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<BeautyProfile> get serializer => _$BeautyProfileSerializer();
}

class _$BeautyProfileSerializer implements PrimitiveSerializer<BeautyProfile> {
  @override
  final Iterable<Type> types = const [BeautyProfile, _$BeautyProfile];

  @override
  final String wireName = r'BeautyProfile';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    BeautyProfile object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'consent_id';
    yield serializers.serialize(
      object.consentId,
      specifiedType: const FullType(String),
    );
    yield r'self_reported_data';
    yield serializers.serialize(
      object.selfReportedData,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    BeautyProfile object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required BeautyProfileBuilder result,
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
        case r'self_reported_data':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.selfReportedData.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  BeautyProfile deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = BeautyProfileBuilder();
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
