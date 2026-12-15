//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/search_index_run_status_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'search_index_run.g.dart';

/// SearchIndexRun
///
/// Properties:
/// * [id]
/// * [alias]
/// * [indexName]
/// * [backend]
/// * [status]
/// * [documentCount]
/// * [sourceCount]
/// * [checksumSha256]
/// * [mappingVersion]
/// * [startedAt]
/// * [completedAt]
/// * [error]
/// * [initiatedBy]
@BuiltValue()
abstract class SearchIndexRun implements Built<SearchIndexRun, SearchIndexRunBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'alias')
  String get alias;

  @BuiltValueField(wireName: r'index_name')
  String get indexName;

  @BuiltValueField(wireName: r'backend')
  String get backend;

  @BuiltValueField(wireName: r'status')
  SearchIndexRunStatusEnum get status;
  // enum statusEnum {  running,  ready,  failed,  superseded,  };

  @BuiltValueField(wireName: r'document_count')
  int get documentCount;

  @BuiltValueField(wireName: r'source_count')
  int get sourceCount;

  @BuiltValueField(wireName: r'checksum_sha256')
  String get checksumSha256;

  @BuiltValueField(wireName: r'mapping_version')
  int get mappingVersion;

  @BuiltValueField(wireName: r'started_at')
  DateTime get startedAt;

  @BuiltValueField(wireName: r'completed_at')
  DateTime? get completedAt;

  @BuiltValueField(wireName: r'error')
  String get error;

  @BuiltValueField(wireName: r'initiated_by')
  String? get initiatedBy;

  SearchIndexRun._();

  factory SearchIndexRun([void updates(SearchIndexRunBuilder b)]) = _$SearchIndexRun;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SearchIndexRunBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SearchIndexRun> get serializer => _$SearchIndexRunSerializer();
}

class _$SearchIndexRunSerializer implements PrimitiveSerializer<SearchIndexRun> {
  @override
  final Iterable<Type> types = const [SearchIndexRun, _$SearchIndexRun];

  @override
  final String wireName = r'SearchIndexRun';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SearchIndexRun object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'alias';
    yield serializers.serialize(
      object.alias,
      specifiedType: const FullType(String),
    );
    yield r'index_name';
    yield serializers.serialize(
      object.indexName,
      specifiedType: const FullType(String),
    );
    yield r'backend';
    yield serializers.serialize(
      object.backend,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(SearchIndexRunStatusEnum),
    );
    yield r'document_count';
    yield serializers.serialize(
      object.documentCount,
      specifiedType: const FullType(int),
    );
    yield r'source_count';
    yield serializers.serialize(
      object.sourceCount,
      specifiedType: const FullType(int),
    );
    yield r'checksum_sha256';
    yield serializers.serialize(
      object.checksumSha256,
      specifiedType: const FullType(String),
    );
    yield r'mapping_version';
    yield serializers.serialize(
      object.mappingVersion,
      specifiedType: const FullType(int),
    );
    yield r'started_at';
    yield serializers.serialize(
      object.startedAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'completed_at';
    yield object.completedAt == null ? null : serializers.serialize(
      object.completedAt,
      specifiedType: const FullType.nullable(DateTime),
    );
    yield r'error';
    yield serializers.serialize(
      object.error,
      specifiedType: const FullType(String),
    );
    yield r'initiated_by';
    yield object.initiatedBy == null ? null : serializers.serialize(
      object.initiatedBy,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SearchIndexRun object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SearchIndexRunBuilder result,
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
        case r'alias':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.alias = valueDes;
          break;
        case r'index_name':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.indexName = valueDes;
          break;
        case r'backend':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.backend = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SearchIndexRunStatusEnum),
          ) as SearchIndexRunStatusEnum;
          result.status = valueDes;
          break;
        case r'document_count':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.documentCount = valueDes;
          break;
        case r'source_count':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.sourceCount = valueDes;
          break;
        case r'checksum_sha256':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.checksumSha256 = valueDes;
          break;
        case r'mapping_version':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.mappingVersion = valueDes;
          break;
        case r'started_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.startedAt = valueDes;
          break;
        case r'completed_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.completedAt = valueDes;
          break;
        case r'error':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.error = valueDes;
          break;
        case r'initiated_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.initiatedBy = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SearchIndexRun deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SearchIndexRunBuilder();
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
