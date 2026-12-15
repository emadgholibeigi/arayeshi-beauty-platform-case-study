//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'otp_request_purpose_enum.g.dart';

class OtpRequestPurposeEnum extends EnumClass {

  /// * `login` - login * `recovery` - recovery
  @BuiltValueEnumConst(wireName: r'login')
  static const OtpRequestPurposeEnum login = _$login;
  /// * `login` - login * `recovery` - recovery
  @BuiltValueEnumConst(wireName: r'recovery')
  static const OtpRequestPurposeEnum recovery = _$recovery;

  static Serializer<OtpRequestPurposeEnum> get serializer => _$otpRequestPurposeEnumSerializer;

  const OtpRequestPurposeEnum._(String name): super(name);

  static BuiltSet<OtpRequestPurposeEnum> get values => _$values;
  static OtpRequestPurposeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class OtpRequestPurposeEnumMixin = Object with _$OtpRequestPurposeEnumMixin;
