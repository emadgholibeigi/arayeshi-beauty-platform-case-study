//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'ticket_input_severity_enum.g.dart';

class TicketInputSeverityEnum extends EnumClass {

  /// * `low` - low * `normal` - normal * `high` - high * `urgent` - urgent
  @BuiltValueEnumConst(wireName: r'low')
  static const TicketInputSeverityEnum low = _$low;
  /// * `low` - low * `normal` - normal * `high` - high * `urgent` - urgent
  @BuiltValueEnumConst(wireName: r'normal')
  static const TicketInputSeverityEnum normal = _$normal;
  /// * `low` - low * `normal` - normal * `high` - high * `urgent` - urgent
  @BuiltValueEnumConst(wireName: r'high')
  static const TicketInputSeverityEnum high = _$high;
  /// * `low` - low * `normal` - normal * `high` - high * `urgent` - urgent
  @BuiltValueEnumConst(wireName: r'urgent')
  static const TicketInputSeverityEnum urgent = _$urgent;

  static Serializer<TicketInputSeverityEnum> get serializer => _$ticketInputSeverityEnumSerializer;

  const TicketInputSeverityEnum._(String name): super(name);

  static BuiltSet<TicketInputSeverityEnum> get values => _$values;
  static TicketInputSeverityEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class TicketInputSeverityEnumMixin = Object with _$TicketInputSeverityEnumMixin;
