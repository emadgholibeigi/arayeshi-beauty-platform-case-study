//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/authenticity_evidence_source_url.dart';
import 'package:arayeshi_api/src/model/content_revision_state_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'content_revision.g.dart';

/// ContentRevision
///
/// Properties:
/// * [id]
/// * [createdAt]
/// * [updatedAt]
/// * [revisionNumber]
/// * [state]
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
/// * [contentHash]
/// * [changeSummary]
/// * [submittedAt]
/// * [reviewedAt]
/// * [reviewNote]
/// * [publishedAt]
/// * [knowledgeEligible]
/// * [entry]
/// * [createdBy]
/// * [reviewedBy]
/// * [publishedBy]
@BuiltValue()
abstract class ContentRevision implements Built<ContentRevision, ContentRevisionBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'revision_number')
  int get revisionNumber;

  @BuiltValueField(wireName: r'state')
  ContentRevisionStateEnum? get state;
  // enum stateEnum {  draft,  in_review,  changes_requested,  approved,  published,  superseded,  suspended,  archived,  };

  @BuiltValueField(wireName: r'title')
  String get title;

  @BuiltValueField(wireName: r'excerpt')
  String get excerpt;

  @BuiltValueField(wireName: r'body')
  JsonObject? get body;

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
  JsonObject? get relatedEntities;

  @BuiltValueField(wireName: r'content_hash')
  String get contentHash;

  @BuiltValueField(wireName: r'change_summary')
  String get changeSummary;

  @BuiltValueField(wireName: r'submitted_at')
  DateTime? get submittedAt;

  @BuiltValueField(wireName: r'reviewed_at')
  DateTime? get reviewedAt;

  @BuiltValueField(wireName: r'review_note')
  String? get reviewNote;

  @BuiltValueField(wireName: r'published_at')
  DateTime? get publishedAt;

  @BuiltValueField(wireName: r'knowledge_eligible')
  bool? get knowledgeEligible;

  @BuiltValueField(wireName: r'entry')
  String get entry;

  @BuiltValueField(wireName: r'created_by')
  String get createdBy;

  @BuiltValueField(wireName: r'reviewed_by')
  String? get reviewedBy;

  @BuiltValueField(wireName: r'published_by')
  String? get publishedBy;

  ContentRevision._();

  factory ContentRevision([void updates(ContentRevisionBuilder b)]) = _$ContentRevision;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ContentRevisionBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ContentRevision> get serializer => _$ContentRevisionSerializer();
}

class _$ContentRevisionSerializer implements PrimitiveSerializer<ContentRevision> {
  @override
  final Iterable<Type> types = const [ContentRevision, _$ContentRevision];

  @override
  final String wireName = r'ContentRevision';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ContentRevision object, {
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
    yield r'revision_number';
    yield serializers.serialize(
      object.revisionNumber,
      specifiedType: const FullType(int),
    );
    if (object.state != null) {
      yield r'state';
      yield serializers.serialize(
        object.state,
        specifiedType: const FullType(ContentRevisionStateEnum),
      );
    }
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
    if (object.body != null) {
      yield r'body';
      yield serializers.serialize(
        object.body,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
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
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    yield r'content_hash';
    yield serializers.serialize(
      object.contentHash,
      specifiedType: const FullType(String),
    );
    yield r'change_summary';
    yield serializers.serialize(
      object.changeSummary,
      specifiedType: const FullType(String),
    );
    if (object.submittedAt != null) {
      yield r'submitted_at';
      yield serializers.serialize(
        object.submittedAt,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    if (object.reviewedAt != null) {
      yield r'reviewed_at';
      yield serializers.serialize(
        object.reviewedAt,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    if (object.reviewNote != null) {
      yield r'review_note';
      yield serializers.serialize(
        object.reviewNote,
        specifiedType: const FullType(String),
      );
    }
    if (object.publishedAt != null) {
      yield r'published_at';
      yield serializers.serialize(
        object.publishedAt,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    if (object.knowledgeEligible != null) {
      yield r'knowledge_eligible';
      yield serializers.serialize(
        object.knowledgeEligible,
        specifiedType: const FullType(bool),
      );
    }
    yield r'entry';
    yield serializers.serialize(
      object.entry,
      specifiedType: const FullType(String),
    );
    yield r'created_by';
    yield serializers.serialize(
      object.createdBy,
      specifiedType: const FullType(String),
    );
    if (object.reviewedBy != null) {
      yield r'reviewed_by';
      yield serializers.serialize(
        object.reviewedBy,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.publishedBy != null) {
      yield r'published_by';
      yield serializers.serialize(
        object.publishedBy,
        specifiedType: const FullType.nullable(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ContentRevision object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ContentRevisionBuilder result,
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
        case r'revision_number':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.revisionNumber = valueDes;
          break;
        case r'state':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(ContentRevisionStateEnum),
          ) as ContentRevisionStateEnum?;
          if (valueDes == null) continue;
          result.state = valueDes;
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
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.body = valueDes;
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
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.relatedEntities = valueDes;
          break;
        case r'content_hash':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.contentHash = valueDes;
          break;
        case r'change_summary':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.changeSummary = valueDes;
          break;
        case r'submitted_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.submittedAt = valueDes;
          break;
        case r'reviewed_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.reviewedAt = valueDes;
          break;
        case r'review_note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.reviewNote = valueDes;
          break;
        case r'published_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.publishedAt = valueDes;
          break;
        case r'knowledge_eligible':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(bool),
          ) as bool?;
          if (valueDes == null) continue;
          result.knowledgeEligible = valueDes;
          break;
        case r'entry':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.entry = valueDes;
          break;
        case r'created_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.createdBy = valueDes;
          break;
        case r'reviewed_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.reviewedBy = valueDes;
          break;
        case r'published_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.publishedBy = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ContentRevision deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ContentRevisionBuilder();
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
