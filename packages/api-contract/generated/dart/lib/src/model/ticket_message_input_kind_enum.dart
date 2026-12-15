//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'ticket_message_input_kind_enum.g.dart';

class TicketMessageInputKindEnum extends EnumClass {

  /// * `public` - public * `internal` - internal
  @BuiltValueEnumConst(wireName: r'public')
  static const TicketMessageInputKindEnum public = _$public;
  /// * `public` - public * `internal` - internal
  @BuiltValueEnumConst(wireName: r'internal')
  static const TicketMessageInputKindEnum internal = _$internal;

  static Serializer<TicketMessageInputKindEnum> get serializer => _$ticketMessageInputKindEnumSerializer;

  const TicketMessageInputKindEnum._(String name): super(name);

  static BuiltSet<TicketMessageInputKindEnum> get values => _$values;
  static TicketMessageInputKindEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class TicketMessageInputKindEnumMixin = Object with _$TicketMessageInputKindEnumMixin;
