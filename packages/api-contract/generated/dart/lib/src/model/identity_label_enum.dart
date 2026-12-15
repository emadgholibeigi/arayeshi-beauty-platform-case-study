//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'identity_label_enum.g.dart';

class IdentityLabelEnum extends EnumClass {

  /// * `customer` - customer * `seller` - seller * `expert` - expert
  @BuiltValueEnumConst(wireName: r'customer')
  static const IdentityLabelEnum customer = _$customer;
  /// * `customer` - customer * `seller` - seller * `expert` - expert
  @BuiltValueEnumConst(wireName: r'seller')
  static const IdentityLabelEnum seller = _$seller;
  /// * `customer` - customer * `seller` - seller * `expert` - expert
  @BuiltValueEnumConst(wireName: r'expert')
  static const IdentityLabelEnum expert = _$expert;

  static Serializer<IdentityLabelEnum> get serializer => _$identityLabelEnumSerializer;

  const IdentityLabelEnum._(String name): super(name);

  static BuiltSet<IdentityLabelEnum> get values => _$values;
  static IdentityLabelEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class IdentityLabelEnumMixin = Object with _$IdentityLabelEnumMixin;
