//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/seller_feed_run_status_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'seller_feed_run.g.dart';

/// SellerFeedRun
///
/// Properties:
/// * [id]
/// * [idempotencyKey]
/// * [status]
/// * [receivedRows]
/// * [appliedRows]
/// * [gapRows]
/// * [errorRows]
/// * [checksumSha256]
/// * [sourceTimestamp]
/// * [errors]
/// * [startedAt]
/// * [completedAt]
/// * [feed]
@BuiltValue()
abstract class SellerFeedRun implements Built<SellerFeedRun, SellerFeedRunBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'idempotency_key')
  String get idempotencyKey;

  @BuiltValueField(wireName: r'status')
  SellerFeedRunStatusEnum get status;
  // enum statusEnum {  running,  succeeded,  partial,  failed,  };

  @BuiltValueField(wireName: r'received_rows')
  int get receivedRows;

  @BuiltValueField(wireName: r'applied_rows')
  int get appliedRows;

  @BuiltValueField(wireName: r'gap_rows')
  int get gapRows;

  @BuiltValueField(wireName: r'error_rows')
  int get errorRows;

  @BuiltValueField(wireName: r'checksum_sha256')
  String get checksumSha256;

  @BuiltValueField(wireName: r'source_timestamp')
  DateTime get sourceTimestamp;

  @BuiltValueField(wireName: r'errors')
  JsonObject? get errors;

  @BuiltValueField(wireName: r'started_at')
  DateTime get startedAt;

  @BuiltValueField(wireName: r'completed_at')
  DateTime? get completedAt;

  @BuiltValueField(wireName: r'feed')
  String get feed;

  SellerFeedRun._();

  factory SellerFeedRun([void updates(SellerFeedRunBuilder b)]) = _$SellerFeedRun;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SellerFeedRunBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SellerFeedRun> get serializer => _$SellerFeedRunSerializer();
}

class _$SellerFeedRunSerializer implements PrimitiveSerializer<SellerFeedRun> {
  @override
  final Iterable<Type> types = const [SellerFeedRun, _$SellerFeedRun];

  @override
  final String wireName = r'SellerFeedRun';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SellerFeedRun object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'idempotency_key';
    yield serializers.serialize(
      object.idempotencyKey,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(SellerFeedRunStatusEnum),
    );
    yield r'received_rows';
    yield serializers.serialize(
      object.receivedRows,
      specifiedType: const FullType(int),
    );
    yield r'applied_rows';
    yield serializers.serialize(
      object.appliedRows,
      specifiedType: const FullType(int),
    );
    yield r'gap_rows';
    yield serializers.serialize(
      object.gapRows,
      specifiedType: const FullType(int),
    );
    yield r'error_rows';
    yield serializers.serialize(
      object.errorRows,
      specifiedType: const FullType(int),
    );
    yield r'checksum_sha256';
    yield serializers.serialize(
      object.checksumSha256,
      specifiedType: const FullType(String),
    );
    yield r'source_timestamp';
    yield serializers.serialize(
      object.sourceTimestamp,
      specifiedType: const FullType(DateTime),
    );
    yield r'errors';
    yield object.errors == null ? null : serializers.serialize(
      object.errors,
      specifiedType: const FullType.nullable(JsonObject),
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
    yield r'feed';
    yield serializers.serialize(
      object.feed,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    SellerFeedRun object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SellerFeedRunBuilder result,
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
        case r'idempotency_key':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.idempotencyKey = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SellerFeedRunStatusEnum),
          ) as SellerFeedRunStatusEnum;
          result.status = valueDes;
          break;
        case r'received_rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.receivedRows = valueDes;
          break;
        case r'applied_rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.appliedRows = valueDes;
          break;
        case r'gap_rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.gapRows = valueDes;
          break;
        case r'error_rows':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.errorRows = valueDes;
          break;
        case r'checksum_sha256':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.checksumSha256 = valueDes;
          break;
        case r'source_timestamp':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.sourceTimestamp = valueDes;
          break;
        case r'errors':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.errors = valueDes;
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
        case r'feed':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.feed = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SellerFeedRun deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SellerFeedRunBuilder();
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
