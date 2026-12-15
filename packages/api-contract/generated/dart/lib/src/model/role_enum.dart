//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'role_enum.g.dart';

class RoleEnum extends EnumClass {

  /// * `owner` - Owner * `admin` - Admin * `store_manager` - Store manager * `order` - Order * `inventory` - Inventory * `finance` - Finance * `analyst` - Analyst * `support` - Support
  @BuiltValueEnumConst(wireName: r'owner')
  static const RoleEnum owner = _$owner;
  /// * `owner` - Owner * `admin` - Admin * `store_manager` - Store manager * `order` - Order * `inventory` - Inventory * `finance` - Finance * `analyst` - Analyst * `support` - Support
  @BuiltValueEnumConst(wireName: r'admin')
  static const RoleEnum admin = _$admin;
  /// * `owner` - Owner * `admin` - Admin * `store_manager` - Store manager * `order` - Order * `inventory` - Inventory * `finance` - Finance * `analyst` - Analyst * `support` - Support
  @BuiltValueEnumConst(wireName: r'store_manager')
  static const RoleEnum storeManager = _$storeManager;
  /// * `owner` - Owner * `admin` - Admin * `store_manager` - Store manager * `order` - Order * `inventory` - Inventory * `finance` - Finance * `analyst` - Analyst * `support` - Support
  @BuiltValueEnumConst(wireName: r'order')
  static const RoleEnum order = _$order;
  /// * `owner` - Owner * `admin` - Admin * `store_manager` - Store manager * `order` - Order * `inventory` - Inventory * `finance` - Finance * `analyst` - Analyst * `support` - Support
  @BuiltValueEnumConst(wireName: r'inventory')
  static const RoleEnum inventory = _$inventory;
  /// * `owner` - Owner * `admin` - Admin * `store_manager` - Store manager * `order` - Order * `inventory` - Inventory * `finance` - Finance * `analyst` - Analyst * `support` - Support
  @BuiltValueEnumConst(wireName: r'finance')
  static const RoleEnum finance = _$finance;
  /// * `owner` - Owner * `admin` - Admin * `store_manager` - Store manager * `order` - Order * `inventory` - Inventory * `finance` - Finance * `analyst` - Analyst * `support` - Support
  @BuiltValueEnumConst(wireName: r'analyst')
  static const RoleEnum analyst = _$analyst;
  /// * `owner` - Owner * `admin` - Admin * `store_manager` - Store manager * `order` - Order * `inventory` - Inventory * `finance` - Finance * `analyst` - Analyst * `support` - Support
  @BuiltValueEnumConst(wireName: r'support')
  static const RoleEnum support = _$support;

  static Serializer<RoleEnum> get serializer => _$roleEnumSerializer;

  const RoleEnum._(String name): super(name);

  static BuiltSet<RoleEnum> get values => _$values;
  static RoleEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class RoleEnumMixin = Object with _$RoleEnumMixin;
