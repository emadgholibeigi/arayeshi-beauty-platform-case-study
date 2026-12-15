//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/gap_type_enum.dart';
import 'package:arayeshi_api/src/model/search_gap_status_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'search_gap.g.dart';

/// SearchGap
///
/// Properties:
/// * [id]
/// * [createdAt]
/// * [updatedAt]
/// * [locale]
/// * [queryFingerprint]
/// * [normalizedQuery]
/// * [sampleRedacted]
/// * [occurrences]
/// * [gapType]
/// * [status]
/// * [severity]
/// * [dueAt]
/// * [lastSeenAt]
/// * [resolution]
/// * [linkedEntityType]
/// * [linkedEntityId]
/// * [owner]
@BuiltValue()
abstract class SearchGap implements Built<SearchGap, SearchGapBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'updated_at')
  DateTime get updatedAt;

  @BuiltValueField(wireName: r'locale')
  String get locale;

  @BuiltValueField(wireName: r'query_fingerprint')
  String get queryFingerprint;

  @BuiltValueField(wireName: r'normalized_query')
  String get normalizedQuery;

  @BuiltValueField(wireName: r'sample_redacted')
  String get sampleRedacted;

  @BuiltValueField(wireName: r'occurrences')
  int get occurrences;

  @BuiltValueField(wireName: r'gap_type')
  GapTypeEnum? get gapType;
  // enum gapTypeEnum {  unclassified,  synonym,  catalog,  sourcing,  invalid,  };

  @BuiltValueField(wireName: r'status')
  SearchGapStatusEnum? get status;
  // enum statusEnum {  open,  triaged,  resolved,  dismissed,  };

  @BuiltValueField(wireName: r'severity')
  String? get severity;

  @BuiltValueField(wireName: r'due_at')
  DateTime get dueAt;

  @BuiltValueField(wireName: r'last_seen_at')
  DateTime get lastSeenAt;

  @BuiltValueField(wireName: r'resolution')
  String? get resolution;

  @BuiltValueField(wireName: r'linked_entity_type')
  String? get linkedEntityType;

  @BuiltValueField(wireName: r'linked_entity_id')
  String? get linkedEntityId;

  @BuiltValueField(wireName: r'owner')
  String? get owner;

  SearchGap._();

  factory SearchGap([void updates(SearchGapBuilder b)]) = _$SearchGap;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SearchGapBuilder b) => b
      ..locale = 'fa-IR';

  @BuiltValueSerializer(custom: true)
  static Serializer<SearchGap> get serializer => _$SearchGapSerializer();
}

class _$SearchGapSerializer implements PrimitiveSerializer<SearchGap> {
  @override
  final Iterable<Type> types = const [SearchGap, _$SearchGap];

  @override
  final String wireName = r'SearchGap';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SearchGap object, {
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
    yield r'locale';
    yield serializers.serialize(
      object.locale,
      specifiedType: const FullType(String),
    );
    yield r'query_fingerprint';
    yield serializers.serialize(
      object.queryFingerprint,
      specifiedType: const FullType(String),
    );
    yield r'normalized_query';
    yield serializers.serialize(
      object.normalizedQuery,
      specifiedType: const FullType(String),
    );
    yield r'sample_redacted';
    yield serializers.serialize(
      object.sampleRedacted,
      specifiedType: const FullType(String),
    );
    yield r'occurrences';
    yield serializers.serialize(
      object.occurrences,
      specifiedType: const FullType(int),
    );
    if (object.gapType != null) {
      yield r'gap_type';
      yield serializers.serialize(
        object.gapType,
        specifiedType: const FullType(GapTypeEnum),
      );
    }
    if (object.status != null) {
      yield r'status';
      yield serializers.serialize(
        object.status,
        specifiedType: const FullType(SearchGapStatusEnum),
      );
    }
    if (object.severity != null) {
      yield r'severity';
      yield serializers.serialize(
        object.severity,
        specifiedType: const FullType(String),
      );
    }
    yield r'due_at';
    yield serializers.serialize(
      object.dueAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'last_seen_at';
    yield serializers.serialize(
      object.lastSeenAt,
      specifiedType: const FullType(DateTime),
    );
    if (object.resolution != null) {
      yield r'resolution';
      yield serializers.serialize(
        object.resolution,
        specifiedType: const FullType(String),
      );
    }
    if (object.linkedEntityType != null) {
      yield r'linked_entity_type';
      yield serializers.serialize(
        object.linkedEntityType,
        specifiedType: const FullType(String),
      );
    }
    if (object.linkedEntityId != null) {
      yield r'linked_entity_id';
      yield serializers.serialize(
        object.linkedEntityId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.owner != null) {
      yield r'owner';
      yield serializers.serialize(
        object.owner,
        specifiedType: const FullType.nullable(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    SearchGap object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SearchGapBuilder result,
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
            specifiedType: const FullType(String),
          ) as String;
          result.locale = valueDes;
          break;
        case r'query_fingerprint':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.queryFingerprint = valueDes;
          break;
        case r'normalized_query':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.normalizedQuery = valueDes;
          break;
        case r'sample_redacted':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sampleRedacted = valueDes;
          break;
        case r'occurrences':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.occurrences = valueDes;
          break;
        case r'gap_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(GapTypeEnum),
          ) as GapTypeEnum?;
          if (valueDes == null) continue;
          result.gapType = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(SearchGapStatusEnum),
          ) as SearchGapStatusEnum?;
          if (valueDes == null) continue;
          result.status = valueDes;
          break;
        case r'severity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.severity = valueDes;
          break;
        case r'due_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.dueAt = valueDes;
          break;
        case r'last_seen_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.lastSeenAt = valueDes;
          break;
        case r'resolution':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.resolution = valueDes;
          break;
        case r'linked_entity_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.linkedEntityType = valueDes;
          break;
        case r'linked_entity_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.linkedEntityId = valueDes;
          break;
        case r'owner':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.owner = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SearchGap deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SearchGapBuilder();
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
