//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'patched_profile.g.dart';

/// PatchedProfile
///
/// Properties:
/// * [displayName]
/// * [locale]
/// * [timezone]
/// * [displayCurrency]
/// * [calendar]
/// * [accessibilityPreferences]
/// * [personalizationEnabled]
/// * [updatedAt]
@BuiltValue()
abstract class PatchedProfile implements Built<PatchedProfile, PatchedProfileBuilder> {
  @BuiltValueField(wireName: r'display_name')
  String? get displayName;

  @BuiltValueField(wireName: r'locale')
  String? get locale;

  @BuiltValueField(wireName: r'timezone')
  String? get timezone;

  @BuiltValueField(wireName: r'display_currency')
  String? get displayCurrency;

  @BuiltValueField(wireName: r'calendar')
  String? get calendar;

  @BuiltValueField(wireName: r'accessibility_preferences')
  JsonObject? get accessibilityPreferences;

  @BuiltValueField(wireName: r'personalization_enabled')
  bool? get personalizationEnabled;

  @BuiltValueField(wireName: r'updated_at')
  DateTime? get updatedAt;

  PatchedProfile._();

  factory PatchedProfile([void updates(PatchedProfileBuilder b)]) = _$PatchedProfile;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(PatchedProfileBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<PatchedProfile> get serializer => _$PatchedProfileSerializer();
}

class _$PatchedProfileSerializer implements PrimitiveSerializer<PatchedProfile> {
  @override
  final Iterable<Type> types = const [PatchedProfile, _$PatchedProfile];

  @override
  final String wireName = r'PatchedProfile';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    PatchedProfile object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    if (object.displayName != null) {
      yield r'display_name';
      yield serializers.serialize(
        object.displayName,
        specifiedType: const FullType(String),
      );
    }
    if (object.locale != null) {
      yield r'locale';
      yield serializers.serialize(
        object.locale,
        specifiedType: const FullType(String),
      );
    }
    if (object.timezone != null) {
      yield r'timezone';
      yield serializers.serialize(
        object.timezone,
        specifiedType: const FullType(String),
      );
    }
    if (object.displayCurrency != null) {
      yield r'display_currency';
      yield serializers.serialize(
        object.displayCurrency,
        specifiedType: const FullType(String),
      );
    }
    if (object.calendar != null) {
      yield r'calendar';
      yield serializers.serialize(
        object.calendar,
        specifiedType: const FullType(String),
      );
    }
    if (object.accessibilityPreferences != null) {
      yield r'accessibility_preferences';
      yield serializers.serialize(
        object.accessibilityPreferences,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.personalizationEnabled != null) {
      yield r'personalization_enabled';
      yield serializers.serialize(
        object.personalizationEnabled,
        specifiedType: const FullType(bool),
      );
    }
    if (object.updatedAt != null) {
      yield r'updated_at';
      yield serializers.serialize(
        object.updatedAt,
        specifiedType: const FullType(DateTime),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    PatchedProfile object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required PatchedProfileBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'display_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.displayName = valueDes;
          break;
        case r'locale':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.locale = valueDes;
          break;
        case r'timezone':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.timezone = valueDes;
          break;
        case r'display_currency':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.displayCurrency = valueDes;
          break;
        case r'calendar':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.calendar = valueDes;
          break;
        case r'accessibility_preferences':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.accessibilityPreferences = valueDes;
          break;
        case r'personalization_enabled':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.personalizationEnabled = valueDes;
          break;
        case r'updated_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.updatedAt = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  PatchedProfile deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = PatchedProfileBuilder();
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
