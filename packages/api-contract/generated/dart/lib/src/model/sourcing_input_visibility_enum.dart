//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'sourcing_input_visibility_enum.g.dart';

class SourcingInputVisibilityEnum extends EnumClass {

  /// * `private` - private * `public` - public
  @BuiltValueEnumConst(wireName: r'private')
  static const SourcingInputVisibilityEnum private = _$private;
  /// * `private` - private * `public` - public
  @BuiltValueEnumConst(wireName: r'public')
  static const SourcingInputVisibilityEnum public = _$public;

  static Serializer<SourcingInputVisibilityEnum> get serializer => _$sourcingInputVisibilityEnumSerializer;

  const SourcingInputVisibilityEnum._(String name): super(name);

  static BuiltSet<SourcingInputVisibilityEnum> get values => _$values;
  static SourcingInputVisibilityEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SourcingInputVisibilityEnumMixin = Object with _$SourcingInputVisibilityEnumMixin;
