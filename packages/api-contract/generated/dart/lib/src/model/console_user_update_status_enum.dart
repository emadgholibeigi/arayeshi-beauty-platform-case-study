//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'console_user_update_status_enum.g.dart';

class ConsoleUserUpdateStatusEnum extends EnumClass {

  /// * `active` - active * `suspended` - suspended * `deleted` - deleted
  @BuiltValueEnumConst(wireName: r'active')
  static const ConsoleUserUpdateStatusEnum active = _$active;
  /// * `active` - active * `suspended` - suspended * `deleted` - deleted
  @BuiltValueEnumConst(wireName: r'suspended')
  static const ConsoleUserUpdateStatusEnum suspended = _$suspended;
  /// * `active` - active * `suspended` - suspended * `deleted` - deleted
  @BuiltValueEnumConst(wireName: r'deleted')
  static const ConsoleUserUpdateStatusEnum deleted = _$deleted;

  static Serializer<ConsoleUserUpdateStatusEnum> get serializer => _$consoleUserUpdateStatusEnumSerializer;

  const ConsoleUserUpdateStatusEnum._(String name): super(name);

  static BuiltSet<ConsoleUserUpdateStatusEnum> get values => _$values;
  static ConsoleUserUpdateStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ConsoleUserUpdateStatusEnumMixin = Object with _$ConsoleUserUpdateStatusEnumMixin;
