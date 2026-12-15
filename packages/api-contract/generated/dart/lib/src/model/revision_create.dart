//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/evidence_input.dart';
import 'package:arayeshi_api/src/model/entity_type_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'revision_create.g.dart';

/// RevisionCreate
///
/// Properties:
/// * [entityType]
/// * [entityId]
/// * [data]
/// * [changeSummary]
/// * [evidence]
@BuiltValue()
abstract class RevisionCreate implements Built<RevisionCreate, RevisionCreateBuilder> {
  @BuiltValueField(wireName: r'entity_type')
  EntityTypeEnum get entityType;
  // enum entityTypeEnum {  brand,  product,  sku,  };

  @BuiltValueField(wireName: r'entity_id')
  String get entityId;

  @BuiltValueField(wireName: r'data')
  JsonObject? get data;

  @BuiltValueField(wireName: r'change_summary')
  String get changeSummary;

  @BuiltValueField(wireName: r'evidence')
  BuiltList<EvidenceInput> get evidence;

  RevisionCreate._();

  factory RevisionCreate([void updates(RevisionCreateBuilder b)]) = _$RevisionCreate;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(RevisionCreateBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<RevisionCreate> get serializer => _$RevisionCreateSerializer();
}

class _$RevisionCreateSerializer implements PrimitiveSerializer<RevisionCreate> {
  @override
  final Iterable<Type> types = const [RevisionCreate, _$RevisionCreate];

  @override
  final String wireName = r'RevisionCreate';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    RevisionCreate object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'entity_type';
    yield serializers.serialize(
      object.entityType,
      specifiedType: const FullType(EntityTypeEnum),
    );
    yield r'entity_id';
    yield serializers.serialize(
      object.entityId,
      specifiedType: const FullType(String),
    );
    yield r'data';
    yield object.data == null ? null : serializers.serialize(
      object.data,
      specifiedType: const FullType.nullable(JsonObject),
    );
    yield r'change_summary';
    yield serializers.serialize(
      object.changeSummary,
      specifiedType: const FullType(String),
    );
    yield r'evidence';
    yield serializers.serialize(
      object.evidence,
      specifiedType: const FullType(BuiltList, [FullType(EvidenceInput)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    RevisionCreate object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required RevisionCreateBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'entity_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(EntityTypeEnum),
          ) as EntityTypeEnum;
          result.entityType = valueDes;
          break;
        case r'entity_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.entityId = valueDes;
          break;
        case r'data':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.data = valueDes;
          break;
        case r'change_summary':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.changeSummary = valueDes;
          break;
        case r'evidence':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(EvidenceInput)]),
          ) as BuiltList<EvidenceInput>;
          result.evidence.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  RevisionCreate deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = RevisionCreateBuilder();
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
