//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/legal_type_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'application_create.g.dart';

/// ApplicationCreate
///
/// Properties:
/// * [legalType]
/// * [displayName]
/// * [registrationCountry]
/// * [registrationNumber]
/// * [taxId]
/// * [legalName]
/// * [beneficialOwners]
/// * [requestedScopes]
@BuiltValue()
abstract class ApplicationCreate implements Built<ApplicationCreate, ApplicationCreateBuilder> {
  @BuiltValueField(wireName: r'legal_type')
  LegalTypeEnum get legalType;
  // enum legalTypeEnum {  individual,  company,  };

  @BuiltValueField(wireName: r'display_name')
  String get displayName;

  @BuiltValueField(wireName: r'registration_country')
  String get registrationCountry;

  @BuiltValueField(wireName: r'registration_number')
  String get registrationNumber;

  @BuiltValueField(wireName: r'tax_id')
  String? get taxId;

  @BuiltValueField(wireName: r'legal_name')
  String get legalName;

  @BuiltValueField(wireName: r'beneficial_owners')
  BuiltList<BuiltMap<String, JsonObject?>>? get beneficialOwners;

  @BuiltValueField(wireName: r'requested_scopes')
  BuiltList<BuiltMap<String, JsonObject?>>? get requestedScopes;

  ApplicationCreate._();

  factory ApplicationCreate([void updates(ApplicationCreateBuilder b)]) = _$ApplicationCreate;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ApplicationCreateBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ApplicationCreate> get serializer => _$ApplicationCreateSerializer();
}

class _$ApplicationCreateSerializer implements PrimitiveSerializer<ApplicationCreate> {
  @override
  final Iterable<Type> types = const [ApplicationCreate, _$ApplicationCreate];

  @override
  final String wireName = r'ApplicationCreate';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ApplicationCreate object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'legal_type';
    yield serializers.serialize(
      object.legalType,
      specifiedType: const FullType(LegalTypeEnum),
    );
    yield r'display_name';
    yield serializers.serialize(
      object.displayName,
      specifiedType: const FullType(String),
    );
    yield r'registration_country';
    yield serializers.serialize(
      object.registrationCountry,
      specifiedType: const FullType(String),
    );
    yield r'registration_number';
    yield serializers.serialize(
      object.registrationNumber,
      specifiedType: const FullType(String),
    );
    if (object.taxId != null) {
      yield r'tax_id';
      yield serializers.serialize(
        object.taxId,
        specifiedType: const FullType(String),
      );
    }
    yield r'legal_name';
    yield serializers.serialize(
      object.legalName,
      specifiedType: const FullType(String),
    );
    if (object.beneficialOwners != null) {
      yield r'beneficial_owners';
      yield serializers.serialize(
        object.beneficialOwners,
        specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
      );
    }
    if (object.requestedScopes != null) {
      yield r'requested_scopes';
      yield serializers.serialize(
        object.requestedScopes,
        specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ApplicationCreate object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ApplicationCreateBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'legal_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(LegalTypeEnum),
          ) as LegalTypeEnum;
          result.legalType = valueDes;
          break;
        case r'display_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.displayName = valueDes;
          break;
        case r'registration_country':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.registrationCountry = valueDes;
          break;
        case r'registration_number':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.registrationNumber = valueDes;
          break;
        case r'tax_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.taxId = valueDes;
          break;
        case r'legal_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.legalName = valueDes;
          break;
        case r'beneficial_owners':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>?;
          if (valueDes == null) continue;
          result.beneficialOwners.replace(valueDes);
          break;
        case r'requested_scopes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>?;
          if (valueDes == null) continue;
          result.requestedScopes.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ApplicationCreate deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ApplicationCreateBuilder();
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
