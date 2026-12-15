//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'source_status_enum.g.dart';

class SourceStatusEnum extends EnumClass {

  /// * `active` - Active * `review` - Legal review * `paused` - Paused * `revoked` - Revoked
  @BuiltValueEnumConst(wireName: r'active')
  static const SourceStatusEnum active = _$active;
  /// * `active` - Active * `review` - Legal review * `paused` - Paused * `revoked` - Revoked
  @BuiltValueEnumConst(wireName: r'review')
  static const SourceStatusEnum review = _$review;
  /// * `active` - Active * `review` - Legal review * `paused` - Paused * `revoked` - Revoked
  @BuiltValueEnumConst(wireName: r'paused')
  static const SourceStatusEnum paused = _$paused;
  /// * `active` - Active * `review` - Legal review * `paused` - Paused * `revoked` - Revoked
  @BuiltValueEnumConst(wireName: r'revoked')
  static const SourceStatusEnum revoked = _$revoked;

  static Serializer<SourceStatusEnum> get serializer => _$sourceStatusEnumSerializer;

  const SourceStatusEnum._(String name): super(name);

  static BuiltSet<SourceStatusEnum> get values => _$values;
  static SourceStatusEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SourceStatusEnumMixin = Object with _$SourceStatusEnumMixin;
