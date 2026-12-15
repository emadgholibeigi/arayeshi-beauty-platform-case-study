//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'tool_name_enum.g.dart';

class ToolNameEnum extends EnumClass {

  /// * `draft_cart` - draft_cart * `draft_sourcing` - draft_sourcing * `draft_ticket` - draft_ticket * `order_status` - order_status
  @BuiltValueEnumConst(wireName: r'draft_cart')
  static const ToolNameEnum draftCart = _$draftCart;
  /// * `draft_cart` - draft_cart * `draft_sourcing` - draft_sourcing * `draft_ticket` - draft_ticket * `order_status` - order_status
  @BuiltValueEnumConst(wireName: r'draft_sourcing')
  static const ToolNameEnum draftSourcing = _$draftSourcing;
  /// * `draft_cart` - draft_cart * `draft_sourcing` - draft_sourcing * `draft_ticket` - draft_ticket * `order_status` - order_status
  @BuiltValueEnumConst(wireName: r'draft_ticket')
  static const ToolNameEnum draftTicket = _$draftTicket;
  /// * `draft_cart` - draft_cart * `draft_sourcing` - draft_sourcing * `draft_ticket` - draft_ticket * `order_status` - order_status
  @BuiltValueEnumConst(wireName: r'order_status')
  static const ToolNameEnum orderStatus = _$orderStatus;

  static Serializer<ToolNameEnum> get serializer => _$toolNameEnumSerializer;

  const ToolNameEnum._(String name): super(name);

  static BuiltSet<ToolNameEnum> get values => _$values;
  static ToolNameEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ToolNameEnumMixin = Object with _$ToolNameEnumMixin;
