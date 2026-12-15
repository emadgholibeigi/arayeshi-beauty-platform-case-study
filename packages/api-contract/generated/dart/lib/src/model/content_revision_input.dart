//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/authenticity_evidence_source_url.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'content_revision_input.g.dart';

/// ContentRevisionInput
///
/// Properties:
/// * [entry]
/// * [title]
/// * [excerpt]
/// * [body]
/// * [seoTitle]
/// * [seoDescription]
/// * [canonicalPath]
/// * [schemaType]
/// * [sourceLabel]
/// * [sourceUrl]
/// * [relatedEntities]
/// * [knowledgeEligible]
/// * [changeSummary]
@BuiltValue()
abstract class ContentRevisionInput implements Built<ContentRevisionInput, ContentRevisionInputBuilder> {
  @BuiltValueField(wireName: r'entry')
  String get entry;

  @BuiltValueField(wireName: r'title')
  String get title;

  @BuiltValueField(wireName: r'excerpt')
  String get excerpt;

  @BuiltValueField(wireName: r'body')
  BuiltList<BuiltMap<String, JsonObject?>> get body;

  @BuiltValueField(wireName: r'seo_title')
  String get seoTitle;

  @BuiltValueField(wireName: r'seo_description')
  String get seoDescription;

  @BuiltValueField(wireName: r'canonical_path')
  String get canonicalPath;

  @BuiltValueField(wireName: r'schema_type')
  String? get schemaType;

  @BuiltValueField(wireName: r'source_label')
  String get sourceLabel;

  @BuiltValueField(wireName: r'source_url')
  AuthenticityEvidenceSourceUrl? get sourceUrl;

  @BuiltValueField(wireName: r'related_entities')
  BuiltList<BuiltMap<String, JsonObject?>>? get relatedEntities;

  @BuiltValueField(wireName: r'knowledge_eligible')
  bool? get knowledgeEligible;

  @BuiltValueField(wireName: r'change_summary')
  String get changeSummary;

  ContentRevisionInput._();

  factory ContentRevisionInput([void updates(ContentRevisionInputBuilder b)]) = _$ContentRevisionInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ContentRevisionInputBuilder b) => b
      ..schemaType = 'Article'
      ..knowledgeEligible = true;

  @BuiltValueSerializer(custom: true)
  static Serializer<ContentRevisionInput> get serializer => _$ContentRevisionInputSerializer();
}

class _$ContentRevisionInputSerializer implements PrimitiveSerializer<ContentRevisionInput> {
  @override
  final Iterable<Type> types = const [ContentRevisionInput, _$ContentRevisionInput];

  @override
  final String wireName = r'ContentRevisionInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ContentRevisionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'entry';
    yield serializers.serialize(
      object.entry,
      specifiedType: const FullType(String),
    );
    yield r'title';
    yield serializers.serialize(
      object.title,
      specifiedType: const FullType(String),
    );
    yield r'excerpt';
    yield serializers.serialize(
      object.excerpt,
      specifiedType: const FullType(String),
    );
    yield r'body';
    yield serializers.serialize(
      object.body,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
    yield r'seo_title';
    yield serializers.serialize(
      object.seoTitle,
      specifiedType: const FullType(String),
    );
    yield r'seo_description';
    yield serializers.serialize(
      object.seoDescription,
      specifiedType: const FullType(String),
    );
    yield r'canonical_path';
    yield serializers.serialize(
      object.canonicalPath,
      specifiedType: const FullType(String),
    );
    if (object.schemaType != null) {
      yield r'schema_type';
      yield serializers.serialize(
        object.schemaType,
        specifiedType: const FullType(String),
      );
    }
    yield r'source_label';
    yield serializers.serialize(
      object.sourceLabel,
      specifiedType: const FullType(String),
    );
    if (object.sourceUrl != null) {
      yield r'source_url';
      yield serializers.serialize(
        object.sourceUrl,
        specifiedType: const FullType(AuthenticityEvidenceSourceUrl),
      );
    }
    if (object.relatedEntities != null) {
      yield r'related_entities';
      yield serializers.serialize(
        object.relatedEntities,
        specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
      );
    }
    if (object.knowledgeEligible != null) {
      yield r'knowledge_eligible';
      yield serializers.serialize(
        object.knowledgeEligible,
        specifiedType: const FullType(bool),
      );
    }
    yield r'change_summary';
    yield serializers.serialize(
      object.changeSummary,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ContentRevisionInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ContentRevisionInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'entry':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.entry = valueDes;
          break;
        case r'title':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.title = valueDes;
          break;
        case r'excerpt':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.excerpt = valueDes;
          break;
        case r'body':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.body.replace(valueDes);
          break;
        case r'seo_title':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.seoTitle = valueDes;
          break;
        case r'seo_description':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.seoDescription = valueDes;
          break;
        case r'canonical_path':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.canonicalPath = valueDes;
          break;
        case r'schema_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.schemaType = valueDes;
          break;
        case r'source_label':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sourceLabel = valueDes;
          break;
        case r'source_url':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(AuthenticityEvidenceSourceUrl),
          ) as AuthenticityEvidenceSourceUrl?;
          if (valueDes == null) continue;
          result.sourceUrl.replace(valueDes);
          break;
        case r'related_entities':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>?;
          if (valueDes == null) continue;
          result.relatedEntities.replace(valueDes);
          break;
        case r'knowledge_eligible':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.knowledgeEligible = valueDes;
          break;
        case r'change_summary':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.changeSummary = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ContentRevisionInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ContentRevisionInputBuilder();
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
