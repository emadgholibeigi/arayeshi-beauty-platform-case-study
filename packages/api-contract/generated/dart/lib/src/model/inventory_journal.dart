//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/inventory_journal_event_type_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'inventory_journal.g.dart';

/// InventoryJournal
///
/// Properties:
/// * [id]
/// * [eventType]
/// * [onHandDelta]
/// * [reservedDelta]
/// * [damagedDelta]
/// * [onHandAfter]
/// * [reservedAfter]
/// * [damagedAfter]
/// * [availableAfter]
/// * [reasonCode]
/// * [referenceType]
/// * [referenceId]
/// * [idempotencyKey]
/// * [sourceLabel]
/// * [sourceTimestamp]
/// * [createdAt]
/// * [stockItem]
/// * [actor]
@BuiltValue()
abstract class InventoryJournal implements Built<InventoryJournal, InventoryJournalBuilder> {
  @BuiltValueField(wireName: r'id')
  String get id;

  @BuiltValueField(wireName: r'event_type')
  InventoryJournalEventTypeEnum get eventType;
  // enum eventTypeEnum {  opening,  receipt,  adjustment,  damage,  transfer_out,  transfer_in,  count,  reservation,  release,  consume,  };

  @BuiltValueField(wireName: r'on_hand_delta')
  int get onHandDelta;

  @BuiltValueField(wireName: r'reserved_delta')
  int get reservedDelta;

  @BuiltValueField(wireName: r'damaged_delta')
  int get damagedDelta;

  @BuiltValueField(wireName: r'on_hand_after')
  int get onHandAfter;

  @BuiltValueField(wireName: r'reserved_after')
  int get reservedAfter;

  @BuiltValueField(wireName: r'damaged_after')
  int get damagedAfter;

  @BuiltValueField(wireName: r'available_after')
  int get availableAfter;

  @BuiltValueField(wireName: r'reason_code')
  String get reasonCode;

  @BuiltValueField(wireName: r'reference_type')
  String get referenceType;

  @BuiltValueField(wireName: r'reference_id')
  String get referenceId;

  @BuiltValueField(wireName: r'idempotency_key')
  String get idempotencyKey;

  @BuiltValueField(wireName: r'source_label')
  String get sourceLabel;

  @BuiltValueField(wireName: r'source_timestamp')
  DateTime get sourceTimestamp;

  @BuiltValueField(wireName: r'created_at')
  DateTime get createdAt;

  @BuiltValueField(wireName: r'stock_item')
  String get stockItem;

  @BuiltValueField(wireName: r'actor')
  String? get actor;

  InventoryJournal._();

  factory InventoryJournal([void updates(InventoryJournalBuilder b)]) = _$InventoryJournal;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(InventoryJournalBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<InventoryJournal> get serializer => _$InventoryJournalSerializer();
}

class _$InventoryJournalSerializer implements PrimitiveSerializer<InventoryJournal> {
  @override
  final Iterable<Type> types = const [InventoryJournal, _$InventoryJournal];

  @override
  final String wireName = r'InventoryJournal';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    InventoryJournal object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'id';
    yield serializers.serialize(
      object.id,
      specifiedType: const FullType(String),
    );
    yield r'event_type';
    yield serializers.serialize(
      object.eventType,
      specifiedType: const FullType(InventoryJournalEventTypeEnum),
    );
    yield r'on_hand_delta';
    yield serializers.serialize(
      object.onHandDelta,
      specifiedType: const FullType(int),
    );
    yield r'reserved_delta';
    yield serializers.serialize(
      object.reservedDelta,
      specifiedType: const FullType(int),
    );
    yield r'damaged_delta';
    yield serializers.serialize(
      object.damagedDelta,
      specifiedType: const FullType(int),
    );
    yield r'on_hand_after';
    yield serializers.serialize(
      object.onHandAfter,
      specifiedType: const FullType(int),
    );
    yield r'reserved_after';
    yield serializers.serialize(
      object.reservedAfter,
      specifiedType: const FullType(int),
    );
    yield r'damaged_after';
    yield serializers.serialize(
      object.damagedAfter,
      specifiedType: const FullType(int),
    );
    yield r'available_after';
    yield serializers.serialize(
      object.availableAfter,
      specifiedType: const FullType(int),
    );
    yield r'reason_code';
    yield serializers.serialize(
      object.reasonCode,
      specifiedType: const FullType(String),
    );
    yield r'reference_type';
    yield serializers.serialize(
      object.referenceType,
      specifiedType: const FullType(String),
    );
    yield r'reference_id';
    yield serializers.serialize(
      object.referenceId,
      specifiedType: const FullType(String),
    );
    yield r'idempotency_key';
    yield serializers.serialize(
      object.idempotencyKey,
      specifiedType: const FullType(String),
    );
    yield r'source_label';
    yield serializers.serialize(
      object.sourceLabel,
      specifiedType: const FullType(String),
    );
    yield r'source_timestamp';
    yield serializers.serialize(
      object.sourceTimestamp,
      specifiedType: const FullType(DateTime),
    );
    yield r'created_at';
    yield serializers.serialize(
      object.createdAt,
      specifiedType: const FullType(DateTime),
    );
    yield r'stock_item';
    yield serializers.serialize(
      object.stockItem,
      specifiedType: const FullType(String),
    );
    yield r'actor';
    yield object.actor == null ? null : serializers.serialize(
      object.actor,
      specifiedType: const FullType.nullable(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    InventoryJournal object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required InventoryJournalBuilder result,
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
        case r'event_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(InventoryJournalEventTypeEnum),
          ) as InventoryJournalEventTypeEnum;
          result.eventType = valueDes;
          break;
        case r'on_hand_delta':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.onHandDelta = valueDes;
          break;
        case r'reserved_delta':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.reservedDelta = valueDes;
          break;
        case r'damaged_delta':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.damagedDelta = valueDes;
          break;
        case r'on_hand_after':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.onHandAfter = valueDes;
          break;
        case r'reserved_after':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.reservedAfter = valueDes;
          break;
        case r'damaged_after':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.damagedAfter = valueDes;
          break;
        case r'available_after':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.availableAfter = valueDes;
          break;
        case r'reason_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reasonCode = valueDes;
          break;
        case r'reference_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.referenceType = valueDes;
          break;
        case r'reference_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.referenceId = valueDes;
          break;
        case r'idempotency_key':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.idempotencyKey = valueDes;
          break;
        case r'source_label':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.sourceLabel = valueDes;
          break;
        case r'source_timestamp':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.sourceTimestamp = valueDes;
          break;
        case r'created_at':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DateTime),
          ) as DateTime;
          result.createdAt = valueDes;
          break;
        case r'stock_item':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.stockItem = valueDes;
          break;
        case r'actor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.actor = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  InventoryJournal deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = InventoryJournalBuilder();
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
