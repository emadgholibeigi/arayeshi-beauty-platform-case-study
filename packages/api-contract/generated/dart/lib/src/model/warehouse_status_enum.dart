//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'warehouse_status_enum.g.dart';

class WarehouseStatusEnum extends EnumClass {

  /// * `active` - Active * `paused` - Paused * `suspended` - Suspended
  @BuiltValueEnumConst(wireName: r'active')
  static const WarehouseStatusEnum active = _$active;
  /// * `active` - Active * `paused` - Paused * `suspended` - Suspended
  @BuiltValueEnumConst(wireName: r'paused')
  static const WarehouseStatusEnum paused = _$paused;
  /// * `active` - Active * `paused` - Paused * `suspended` - Suspended
  @BuiltValueEnumConst(wireName: r'suspended')
  static const WarehouseStatusEnum suspended = _$suspended;

  static Serializer<WarehouseStatusEnum> get serializer => _$warehouseStatusEnumSerializer;

  const WarehouseStatusEnum._(String name): super(name);

  static BuiltSet<WarehouseStatusEnum> get values => _$values;
  static WarehouseStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class WarehouseStatusEnumMixin = Object with _$WarehouseStatusEnumMixin;
