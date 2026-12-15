//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'data_classification_limit_enum.g.dart';

class DataClassificationLimitEnum extends EnumClass {

  /// * `public` - public * `internal` - internal * `sensitive` - sensitive
  @BuiltValueEnumConst(wireName: r'public')
  static const DataClassificationLimitEnum public = _$public;
  /// * `public` - public * `internal` - internal * `sensitive` - sensitive
  @BuiltValueEnumConst(wireName: r'internal')
  static const DataClassificationLimitEnum internal = _$internal;
  /// * `public` - public * `internal` - internal * `sensitive` - sensitive
  @BuiltValueEnumConst(wireName: r'sensitive')
  static const DataClassificationLimitEnum sensitive = _$sensitive;

  static Serializer<DataClassificationLimitEnum> get serializer => _$dataClassificationLimitEnumSerializer;

  const DataClassificationLimitEnum._(String name): super(name);

  static BuiltSet<DataClassificationLimitEnum> get values => _$values;
  static DataClassificationLimitEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class DataClassificationLimitEnumMixin = Object with _$DataClassificationLimitEnumMixin;
