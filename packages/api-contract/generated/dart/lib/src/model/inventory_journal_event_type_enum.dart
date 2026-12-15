//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'inventory_journal_event_type_enum.g.dart';

class InventoryJournalEventTypeEnum extends EnumClass {

  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'opening')
  static const InventoryJournalEventTypeEnum opening = _$opening;
  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'receipt')
  static const InventoryJournalEventTypeEnum receipt = _$receipt;
  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'adjustment')
  static const InventoryJournalEventTypeEnum adjustment = _$adjustment;
  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'damage')
  static const InventoryJournalEventTypeEnum damage = _$damage;
  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'transfer_out')
  static const InventoryJournalEventTypeEnum transferOut = _$transferOut;
  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'transfer_in')
  static const InventoryJournalEventTypeEnum transferIn = _$transferIn;
  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'count')
  static const InventoryJournalEventTypeEnum count = _$count;
  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'reservation')
  static const InventoryJournalEventTypeEnum reservation = _$reservation;
  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'release')
  static const InventoryJournalEventTypeEnum release = _$release;
  /// * `opening` - Opening * `receipt` - Receipt * `adjustment` - Adjustment * `damage` - Damage * `transfer_out` - Transfer out * `transfer_in` - Transfer in * `count` - Stock count * `reservation` - Reservation * `release` - Release * `consume` - Consume
  @BuiltValueEnumConst(wireName: r'consume')
  static const InventoryJournalEventTypeEnum consume = _$consume;

  static Serializer<InventoryJournalEventTypeEnum> get serializer => _$inventoryJournalEventTypeEnumSerializer;

  const InventoryJournalEventTypeEnum._(String name): super(name);

  static BuiltSet<InventoryJournalEventTypeEnum> get values => _$values;
  static InventoryJournalEventTypeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class InventoryJournalEventTypeEnumMixin = Object with _$InventoryJournalEventTypeEnumMixin;
