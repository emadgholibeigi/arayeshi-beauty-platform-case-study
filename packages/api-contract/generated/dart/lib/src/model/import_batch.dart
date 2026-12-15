//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/import_batch_mode_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/import_batch_status_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'import_batch.g.dart';

/// ImportBatch
///
/// Properties:
/// * [id]
/// * [connector]
/// * [mode]
/// * [status]
/// * [filename]
/// * [checksumSha256]
/// * [totalRows]
/// * [validRows]
/// * [warningRows]
/// * [errorRows]
/// * [initiatedBy]
/// * [appliedAt]
/// * [createdAt]
/// * [rows]
@BuiltValue()
abstract class ImportBatch implements Built<ImportBatch, ImportBatchBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'connector')
  String get connector;

  @BuiltValueField(wireName: r'mode')
  ImportBatchModeEnum? get mode;
  // enum modeEnum {  dry_run,  apply,  };

  @BuiltValueField(wireName: r'status')
  ImportBatchStatusEnum? get status;
  // enum statusEnum {  validating,  ready,  applied,  failed,  };

  @BuiltValueField(wireName: r'filename')
  String? get filename;

  @BuiltValueField(wireName: r'checksum_sha256')
  String get checksumSha256;

  @BuiltValueField(wireName: r'total_rows')
  int? get totalRows;

  @BuiltValueField(wireName: r'valid_rows')
  int? get validRows;

  @BuiltValueField(wireName: r'warning_rows')
  int? get warningRows;

  @BuiltValueField(wireName: r'error_rows')
  int? get errorRows;

  @BuiltValueField(wireName: r'initiated_by')
  String get initiatedBy;

  @BuiltValueField(wireName: r'applied_at')
  DateTime? get appliedAt;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'rows')
  BuiltList<BuiltMap<String, JsonObject?>> get rows;

  ImportBatch._();

  factory ImportBatch([void updates(ImportBatchBuilder b)]) = _$ImportBatch;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ImportBatchBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ImportBatch> get serializer => _$ImportBatchSerializer();
}

class _$ImportBatchSerializer implements PrimitiveSerializer<ImportBatch> {
  @override
  final Iterable<Type> types = const [ImportBatch, _$ImportBatch];

  @override
  final String wireName = r'ImportBatch';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ImportBatch object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'connector';
    yield serializers.serialize(
      object.connector,
      specifiedType: const FullType(String),
    );
    if (object.mode != null) {
      yield r'mode';
      yield serializers.serialize(
        object.mode,
        specifiedType: const FullType(ImportBatchModeEnum),
      );
    }
    if (object.status != null) {
      yield r'status';
      yield serializers.serialize(
        object.status,
        specifiedType: const FullType(ImportBatchStatusEnum),
      );
    }
    if (object.filename != null) {
      yield r'filename';
      yield serializers.serialize(
        object.filename,
        specifiedType: const FullType(String),
      );
    }
    yield r'checksum_sha256';
    yield serializers.serialize(
      object.checksumSha256,
      specifiedType: const FullType(String),
    );
    if (object.totalRows != null) {
      yield r'total_rows';
      yield serializers.serialize(
        object.totalRows,
        specifiedType: const FullType(int),
      );
    }
    if (object.validRows != null) {
      yield r'valid_rows';
      yield serializers.serialize(
        object.validRows,
        specifiedType: const FullType(int),
      );
    }
    if (object.warningRows != null) {
      yield r'warning_rows';
      yield serializers.serialize(
        object.warningRows,
        specifiedType: const FullType(int),
      );
    }
    if (object.errorRows != null) {
      yield r'error_rows';
      yield serializers.serialize(
        object.errorRows,
        specifiedType: const FullType(int),
      );
    }
    yield r'initiated_by';
    yield serializers.serialize(
      object.initiatedBy,
      specifiedType: const FullType(String),
    );
    if (object.appliedAt != null) {
      yield r'applied_at';
      yield serializers.serialize(
        object.appliedAt,
        specifiedType: const FullType.nullable(DateTime),
      );
    }
    yield r'created_at';
    yield serializers.serialize(
      object.createdAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'rows';
    yield serializers.serialize(
      object.rows,
      specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ImportBatch object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ImportBatchBuilder result,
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
        case r'connector':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.connector = valueDes;
          break;
        case r'mode':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(ImportBatchModeEnum),
          ) as ImportBatchModeEnum?;
          if (valueDes == null) continue;
          result.mode = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(ImportBatchStatusEnum),
          ) as ImportBatchStatusEnum?;
          if (valueDes == null) continue;
          result.status = valueDes;
          break;
        case r'filename':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.filename = valueDes;
          break;
        case r'checksum_sha256':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.checksumSha256 = valueDes;
          break;
        case r'total_rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.totalRows = valueDes;
          break;
        case r'valid_rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.validRows = valueDes;
          break;
        case r'warning_rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.warningRows = valueDes;
          break;
        case r'error_rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(int),
          ) as int?;
          if (valueDes == null) continue;
          result.errorRows = valueDes;
          break;
        case r'initiated_by':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.initiatedBy = valueDes;
          break;
        case r'applied_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(DateTime),
          ) as DateTime?;
          if (valueDes == null) continue;
          result.appliedAt = valueDes;
          break;
        case r'created_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.createdAt = valueDes;
          break;
        case r'rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>;
          result.rows.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ImportBatch deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ImportBatchBuilder();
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
