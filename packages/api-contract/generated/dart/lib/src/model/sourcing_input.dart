//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/sourcing_input_visibility_enum.dart';
import 'package:arayeshi_api/src/model/sourcing_input_official_url.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:arayeshi_api/src/model/sourcing_input_request_type_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'sourcing_input.g.dart';

/// SourcingInput
///
/// Properties:
/// * [requestType]
/// * [name]
/// * [latinName]
/// * [brandName]
/// * [officialUrl]
/// * [barcode]
/// * [market]
/// * [visibility]
/// * [details]
@BuiltValue()
abstract class SourcingInput implements Built<SourcingInput, SourcingInputBuilder> {
  @BuiltValueField(wireName: r'request_type')
  SourcingInputRequestTypeEnum get requestType;
  // enum requestTypeEnum {  brand,  product,  variant,  restock,  };

  @BuiltValueField(wireName: r'name')
  String get name;

  @BuiltValueField(wireName: r'latin_name')
  String? get latinName;

  @BuiltValueField(wireName: r'brand_name')
  String? get brandName;

  @BuiltValueField(wireName: r'official_url')
  SourcingInputOfficialUrl? get officialUrl;

  @BuiltValueField(wireName: r'barcode')
  String? get barcode;

  @BuiltValueField(wireName: r'market')
  String get market;

  @BuiltValueField(wireName: r'visibility')
  SourcingInputVisibilityEnum? get visibility;
  // enum visibilityEnum {  private,  public,  };

  @BuiltValueField(wireName: r'details')
  BuiltMap<String, JsonObject?>? get details;

  SourcingInput._();

  factory SourcingInput([void updates(SourcingInputBuilder b)]) = _$SourcingInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SourcingInputBuilder b) => b
      ..visibility = SourcingInputVisibilityEnum.private;

  @BuiltValueSerializer(custom: true)
  static Serializer<SourcingInput> get serializer => _$SourcingInputSerializer();
}

class _$SourcingInputSerializer implements PrimitiveSerializer<SourcingInput> {
  @override
  final Iterable<Type> types = const [SourcingInput, _$SourcingInput];

  @override
  final String wireName = r'SourcingInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SourcingInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'request_type';
    yield serializers.serialize(
      object.requestType,
      specifiedType: const FullType(SourcingInputRequestTypeEnum),
    );
    yield r'name';
    yield serializers.serialize(
      object.name,
      specifiedType: const FullType(String),
    );
    if (object.latinName != null) {
      yield r'latin_name';
      yield serializers.serialize(
        object.latinName,
        specifiedType: const FullType(String),
      );
    }
    if (object.brandName != null) {
      yield r'brand_name';
      yield serializers.serialize(
        object.brandName,
        specifiedType: const FullType(String),
      );
    }
    if (object.officialUrl != null) {
      yield r'official_url';
      yield serializers.serialize(
        object.officialUrl,
        specifiedType: const FullType(SourcingInputOfficialUrl),
      );
    }
    if (object.barcode != null) {
      yield r'barcode';
      yield serializers.serialize(
        object.barcode,
        specifiedType: const FullType(String),
      );
    }
    yield r'market';
    yield serializers.serialize(
      object.market,
      specifiedType: const FullType(String),
    );
    if (object.visibility != null) {
      yield r'visibility';
      yield serializers.serialize(
        object.visibility,
        specifiedType: const FullType(SourcingInputVisibilityEnum),
      );
    }
    if (object.details != null) {
      yield r'details';
      yield serializers.serialize(
        object.details,
        specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    SourcingInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SourcingInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'request_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SourcingInputRequestTypeEnum),
          ) as SourcingInputRequestTypeEnum;
          result.requestType = valueDes;
          break;
        case r'name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.name = valueDes;
          break;
        case r'latin_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.latinName = valueDes;
          break;
        case r'brand_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.brandName = valueDes;
          break;
        case r'official_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(SourcingInputOfficialUrl),
          ) as SourcingInputOfficialUrl?;
          if (valueDes == null) continue;
          result.officialUrl.replace(valueDes);
          break;
        case r'barcode':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.barcode = valueDes;
          break;
        case r'market':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.market = valueDes;
          break;
        case r'visibility':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(SourcingInputVisibilityEnum),
          ) as SourcingInputVisibilityEnum?;
          if (valueDes == null) continue;
          result.visibility = valueDes;
          break;
        case r'details':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>?;
          if (valueDes == null) continue;
          result.details.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SourcingInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SourcingInputBuilder();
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
