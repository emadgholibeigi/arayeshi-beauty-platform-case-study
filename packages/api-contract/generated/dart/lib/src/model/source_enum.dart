//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'source_enum.g.dart';

class SourceEnum extends EnumClass {

  /// * `in_product` - in_product * `support` - support * `review` - review * `search` - search * `return` - return * `consultation` - consultation * `sourcing` - sourcing
  @BuiltValueEnumConst(wireName: r'in_product')
  static const SourceEnum inProduct = _$inProduct;
  /// * `in_product` - in_product * `support` - support * `review` - review * `search` - search * `return` - return * `consultation` - consultation * `sourcing` - sourcing
  @BuiltValueEnumConst(wireName: r'support')
  static const SourceEnum support = _$support;
  /// * `in_product` - in_product * `support` - support * `review` - review * `search` - search * `return` - return * `consultation` - consultation * `sourcing` - sourcing
  @BuiltValueEnumConst(wireName: r'review')
  static const SourceEnum review = _$review;
  /// * `in_product` - in_product * `support` - support * `review` - review * `search` - search * `return` - return * `consultation` - consultation * `sourcing` - sourcing
  @BuiltValueEnumConst(wireName: r'search')
  static const SourceEnum search = _$search;
  /// * `in_product` - in_product * `support` - support * `review` - review * `search` - search * `return` - return * `consultation` - consultation * `sourcing` - sourcing
  @BuiltValueEnumConst(wireName: r'return')
  static const SourceEnum return_ = _$return_;
  /// * `in_product` - in_product * `support` - support * `review` - review * `search` - search * `return` - return * `consultation` - consultation * `sourcing` - sourcing
  @BuiltValueEnumConst(wireName: r'consultation')
  static const SourceEnum consultation = _$consultation;
  /// * `in_product` - in_product * `support` - support * `review` - review * `search` - search * `return` - return * `consultation` - consultation * `sourcing` - sourcing
  @BuiltValueEnumConst(wireName: r'sourcing')
  static const SourceEnum sourcing = _$sourcing;

  static Serializer<SourceEnum> get serializer => _$sourceEnumSerializer;

  const SourceEnum._(String name): super(name);

  static BuiltSet<SourceEnum> get values => _$values;
  static SourceEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class SourceEnumMixin = Object with _$SourceEnumMixin;
