//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/data_type_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'attribute_definition.g.dart';

/// AttributeDefinition
///
/// Properties:
/// * [id]
/// * [createdAt]
/// * [updatedAt]
/// * [code]
/// * [labelFa]
/// * [labelEn]
/// * [dataType]
/// * [unitCode]
/// * [requiredForPublish]
/// * [sensitive]
/// * [filterable]
/// * [searchable]
/// * [enumOptions]
/// * [validationRules]
/// * [schemaVersion]
/// * [category]
@BuiltValue()
abstract class AttributeDefinition implements Built<AttributeDefinition, AttributeDefinitionBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'code')
  String get code;

  @BuiltValueField(wireName: r'label_fa')
  String get labelFa;

  @BuiltValueField(wireName: r'label_en')
  String get labelEn;

  @BuiltValueField(wireName: r'data_type')
  DataTypeEnum get dataType;
  // enum dataTypeEnum {  text,  number,  boolean,  enum,  multi_enum,  color,  quantity,  };

  @BuiltValueField(wireName: r'unit_code')
  String? get unitCode;

  @BuiltValueField(wireName: r'required_for_publish')
  bool? get requiredForPublish;

  @BuiltValueField(wireName: r'sensitive')
  bool? get sensitive;

  @BuiltValueField(wireName: r'filterable')
  bool? get filterable;

  @BuiltValueField(wireName: r'searchable')
  bool? get searchable;

  @BuiltValueField(wireName: r'enum_options')
  JsonObject? get enumOptions;

  @BuiltValueField(wireName: r'validation_rules')
  JsonObject? get validationRules;

  @BuiltValueField(wireName: r'schema_version')
  int? get schemaVersion;

  @BuiltValueField(wireName: r'category')
  String get category;

  AttributeDefinition._();

  factory AttributeDefinition([void updates(AttributeDefinitionBuilder b)]) = _$AttributeDefinition;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AttributeDefinitionBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AttributeDefinition> get serializer => _$AttributeDefinitionSerializer();
}

class _$AttributeDefinitionSerializer implements PrimitiveSerializer<AttributeDefinition> {
  @override
  final Iterable<Type> types = const [AttributeDefinition, _$AttributeDefinition];

  @override
  final String wireName = r'AttributeDefinition';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AttributeDefinition object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'created_at';
    yield serializers.serialize(
      object.createdAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'updated_at';
    yield serializers.serialize(
      object.updatedAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'code';
    yield serializers.serialize(
      object.code,
      specifiedType: const FullType(String),
    );
    yield r'label_fa';
    yield serializers.serialize(
      object.labelFa,
      specifiedType: const FullType(String),
    );
    yield r'label_en';
    yield serializers.serialize(
      object.labelEn,
      specifiedType: const FullType(String),
    );
    yield r'data_type';
    yield serializers.serialize(
      object.dataType,
      specifiedType: const FullType(DataTypeEnum),
    );
    if (object.unitCode != null) {
      yield r'unit_code';
      yield serializers.serialize(
        object.unitCode,
        specifiedType: const FullType(String),
      );
    }
    if (object.requiredForPublish != null) {
      yield r'required_for_publish';
      yield serializers.serialize(
        object.requiredForPublish,
        specifiedType: const FullType(bool),
      );
    }
    if (object.sensitive != null) {
      yield r'sensitive';
      yield serializers.serialize(
        object.sensitive,
        specifiedType: const FullType(bool),
      );
    }
    if (object.filterable != null) {
      yield r'filterable';
      yield serializers.serialize(
        object.filterable,
        specifiedType: const FullType(bool),
      );
    }
    if (object.searchable != null) {
      yield r'searchable';
      yield serializers.serialize(
        object.searchable,
        specifiedType: const FullType(bool),
      );
    }
    if (object.enumOptions != null) {
      yield r'enum_options';
      yield serializers.serialize(
        object.enumOptions,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.validationRules != null) {
      yield r'validation_rules';
      yield serializers.serialize(
        object.validationRules,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    if (object.schemaVersion != null) {
      yield r'schema_version';
      yield serializers.serialize(
        object.schemaVersion,
        specifiedType: const FullType(int),
      );
    }
    yield r'category';
    yield serializers.serialize(
      object.category,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    AttributeDefinition object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AttributeDefinitionBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.id = valueDes;
          break;
        case r'created_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.createdAt = valueDes;
          break;
        case r'updated_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.updatedAt = valueDes;
          break;
        case r'code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.code = valueDes;
          break;
        case r'label_fa':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.labelFa = valueDes;
          break;
        case r'label_en':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.labelEn = valueDes;
          break;
        case r'data_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DataTypeEnum),
          ) as DataTypeEnum;
          result.dataType = valueDes;
          break;
        case r'unit_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.unitCode = valueDes;
          break;
        case r'required_for_publish':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.requiredForPublish = valueDes;
          break;
        case r'sensitive':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.sensitive = valueDes;
          break;
        case r'filterable':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.filterable = valueDes;
          break;
        case r'searchable':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.searchable = valueDes;
          break;
        case r'enum_options':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.enumOptions = valueDes;
          break;
        case r'validation_rules':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.validationRules = valueDes;
          break;
        case r'schema_version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.schemaVersion = valueDes;
          break;
        case r'category':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.category = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AttributeDefinition deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AttributeDefinitionBuilder();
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
