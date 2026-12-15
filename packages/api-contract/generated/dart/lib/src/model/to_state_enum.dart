//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'to_state_enum.g.dart';

class ToStateEnum extends EnumClass {

  /// * `open` - open * `pending_customer` - pending_customer * `pending_seller` - pending_seller * `pending_internal` - pending_internal * `escalated` - escalated * `resolved` - resolved * `closed` - closed * `reopened` - reopened
  @BuiltValueEnumConst(wireName: r'open')
  static const ToStateEnum open = _$open;
  /// * `open` - open * `pending_customer` - pending_customer * `pending_seller` - pending_seller * `pending_internal` - pending_internal * `escalated` - escalated * `resolved` - resolved * `closed` - closed * `reopened` - reopened
  @BuiltValueEnumConst(wireName: r'pending_customer')
  static const ToStateEnum pendingCustomer = _$pendingCustomer;
  /// * `open` - open * `pending_customer` - pending_customer * `pending_seller` - pending_seller * `pending_internal` - pending_internal * `escalated` - escalated * `resolved` - resolved * `closed` - closed * `reopened` - reopened
  @BuiltValueEnumConst(wireName: r'pending_seller')
  static const ToStateEnum pendingSeller = _$pendingSeller;
  /// * `open` - open * `pending_customer` - pending_customer * `pending_seller` - pending_seller * `pending_internal` - pending_internal * `escalated` - escalated * `resolved` - resolved * `closed` - closed * `reopened` - reopened
  @BuiltValueEnumConst(wireName: r'pending_internal')
  static const ToStateEnum pendingInternal = _$pendingInternal;
  /// * `open` - open * `pending_customer` - pending_customer * `pending_seller` - pending_seller * `pending_internal` - pending_internal * `escalated` - escalated * `resolved` - resolved * `closed` - closed * `reopened` - reopened
  @BuiltValueEnumConst(wireName: r'escalated')
  static const ToStateEnum escalated = _$escalated;
  /// * `open` - open * `pending_customer` - pending_customer * `pending_seller` - pending_seller * `pending_internal` - pending_internal * `escalated` - escalated * `resolved` - resolved * `closed` - closed * `reopened` - reopened
  @BuiltValueEnumConst(wireName: r'resolved')
  static const ToStateEnum resolved = _$resolved;
  /// * `open` - open * `pending_customer` - pending_customer * `pending_seller` - pending_seller * `pending_internal` - pending_internal * `escalated` - escalated * `resolved` - resolved * `closed` - closed * `reopened` - reopened
  @BuiltValueEnumConst(wireName: r'closed')
  static const ToStateEnum closed = _$closed;
  /// * `open` - open * `pending_customer` - pending_customer * `pending_seller` - pending_seller * `pending_internal` - pending_internal * `escalated` - escalated * `resolved` - resolved * `closed` - closed * `reopened` - reopened
  @BuiltValueEnumConst(wireName: r'reopened')
  static const ToStateEnum reopened = _$reopened;

  static Serializer<ToStateEnum> get serializer => _$toStateEnumSerializer;

  const ToStateEnum._(String name): super(name);

  static BuiltSet<ToStateEnum> get values => _$values;
  static ToStateEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ToStateEnumMixin = Object with _$ToStateEnumMixin;
