//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/synonym_rule_status_enum.dart';
import 'package:arayeshi_api/src/model/authenticity_evidence_source_url.dart';
import 'package:arayeshi_api/src/model/synonym_rule_kind_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'synonym_rule.g.dart';

/// SynonymRule
///
/// Properties:
/// * [id]
/// * [createdAt]
/// * [updatedAt]
/// * [locale]
/// * [canonical]
/// * [normalizedCanonical]
/// * [terms]
/// * [normalizedTerms]
/// * [kind]
/// * [status]
/// * [sourceLabel]
/// * [sourceUrl]
/// * [reviewedAt]
/// * [owner]
/// * [reviewedBy]
@BuiltValue()
abstract class SynonymRule implements Built<SynonymRule, SynonymRuleBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'locale')
  String? get locale;

  @BuiltValueField(wireName: r'canonical')
  String get canonical;

  @BuiltValueField(wireName: r'normalized_canonical')
  String get normalizedCanonical;

  @BuiltValueField(wireName: r'terms')
  JsonObject? get terms;

  @BuiltValueField(wireName: r'normalized_terms')
  JsonObject? get normalizedTerms;

  @BuiltValueField(wireName: r'kind')
  SynonymRuleKindEnum get kind;
  // enum kindEnum {  equivalent,  typo,  transliteration,  local_name,  };

  @BuiltValueField(wireName: r'status')
  SynonymRuleStatusEnum? get status;
  // enum statusEnum {  draft,  active,  suspended,  };

  @BuiltValueField(wireName: r'source_label')
  String get sourceLabel;

  @BuiltValueField(wireName: r'source_url')
  AuthenticityEvidenceSourceUrl? get sourceUrl;

  @BuiltValueField(wireName: r'reviewed_at')
  DateTime? get reviewedAt;

  @BuiltValueField(wireName: r'owner')
  String? get owner;

  @BuiltValueField(wireName: r'reviewed_by')
  String? get reviewedBy;

  SynonymRule._();

  factory SynonymRule([void updates(SynonymRuleBuilder b)]) = _$SynonymRule;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SynonymRuleBuilder b) => b
      ..locale = 'fa-IR';

  @BuiltValueSerializer(custom: true)
  static Serializer<SynonymRule> get serializer => _$SynonymRuleSerializer();
}

class _$SynonymRuleSerializer implements PrimitiveSerializer<SynonymRule> {
  @override
  final Iterable<Type> types = const [SynonymRule, _$SynonymRule];

  @override
  final String wireName = r'SynonymRule';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SynonymRule object, {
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
    if (object.locale != null) {
      yield r'locale';
      yield serializers.serialize(
        object.locale,
        specifiedType: const FullType(String),
      );
    }
    yield r'canonical';
    yield serializers.serialize(
      object.canonical,
      specifiedType: const FullType(String),
    );
    yield r'normalized_canonical';
    yield serializers.serialize(
      object.normalizedCanonical,
      specifiedType: const FullType(String),
    );
    if (object.terms != null) {
      yield r'terms';
      yield serializers.serialize(
        object.terms,
        specifiedType: const FullType.nullable(JsonObject),
      );
    }
    yield r'normalized_terms';
    yield object.normalizedTerms == null ? null : serializers.serialize(
      object.normalizedTerms,
      specifiedType: const FullType.nullable(JsonObject),
    );
    yield r'kind';
    yield serializers.serialize(
      object.kind,
      specifiedType: const FullType(SynonymRuleKindEnum),
    );
    if (object.status != null) {
      yield r'status';
      yield serializers.serialize(
        object.status,
        specifiedType: const FullType(SynonymRuleStatusEnum),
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
    yield r'reviewed_at';
    yield object.reviewedAt == null ? null : serializers.serialize(
      object.reviewedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'owner';
    yield object.owner == null ? null : serializers.serialize(
      object.owner,
      specifiedType: const FullType.nullable(String),
    );
    yield r'reviewed_by';
    yield object.reviewedBy == null ? null : serializers.serialize(
      object.reviewedBy,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SynonymRule object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SynonymRuleBuilder result,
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
        case r'locale':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.locale = valueDes;
          break;
        case r'canonical':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.canonical = valueDes;
          break;
        case r'normalized_canonical':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.normalizedCanonical = valueDes;
          break;
        case r'terms':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.terms = valueDes;
          break;
        case r'normalized_terms':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.normalizedTerms = valueDes;
          break;
        case r'kind':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SynonymRuleKindEnum),
          ) as SynonymRuleKindEnum;
          result.kind = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(SynonymRuleStatusEnum),
          ) as SynonymRuleStatusEnum?;
          if (valueDes == null) continue;
          result.status = valueDes;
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
        case r'reviewed_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.reviewedAt = valueDes;
          break;
        case r'owner':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.owner = valueDes;
          break;
        case r'reviewed_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.reviewedBy = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SynonymRule deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SynonymRuleBuilder();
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
