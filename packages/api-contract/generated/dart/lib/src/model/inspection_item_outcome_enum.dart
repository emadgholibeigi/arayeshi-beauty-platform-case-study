//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'inspection_item_outcome_enum.g.dart';

class InspectionItemOutcomeEnum extends EnumClass {

  /// * `restock` - restock * `damaged` - damaged * `counterfeit_suspected` - counterfeit_suspected * `customer_damage` - customer_damage * `dispose` - dispose
  @BuiltValueEnumConst(wireName: r'restock')
  static const InspectionItemOutcomeEnum restock = _$restock;
  /// * `restock` - restock * `damaged` - damaged * `counterfeit_suspected` - counterfeit_suspected * `customer_damage` - customer_damage * `dispose` - dispose
  @BuiltValueEnumConst(wireName: r'damaged')
  static const InspectionItemOutcomeEnum damaged = _$damaged;
  /// * `restock` - restock * `damaged` - damaged * `counterfeit_suspected` - counterfeit_suspected * `customer_damage` - customer_damage * `dispose` - dispose
  @BuiltValueEnumConst(wireName: r'counterfeit_suspected')
  static const InspectionItemOutcomeEnum counterfeitSuspected = _$counterfeitSuspected;
  /// * `restock` - restock * `damaged` - damaged * `counterfeit_suspected` - counterfeit_suspected * `customer_damage` - customer_damage * `dispose` - dispose
  @BuiltValueEnumConst(wireName: r'customer_damage')
  static const InspectionItemOutcomeEnum customerDamage = _$customerDamage;
  /// * `restock` - restock * `damaged` - damaged * `counterfeit_suspected` - counterfeit_suspected * `customer_damage` - customer_damage * `dispose` - dispose
  @BuiltValueEnumConst(wireName: r'dispose')
  static const InspectionItemOutcomeEnum dispose = _$dispose;

  static Serializer<InspectionItemOutcomeEnum> get serializer => _$inspectionItemOutcomeEnumSerializer;

  const InspectionItemOutcomeEnum._(String name): super(name);

  static BuiltSet<InspectionItemOutcomeEnum> get values => _$values;
  static InspectionItemOutcomeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class InspectionItemOutcomeEnumMixin = Object with _$InspectionItemOutcomeEnumMixin;
