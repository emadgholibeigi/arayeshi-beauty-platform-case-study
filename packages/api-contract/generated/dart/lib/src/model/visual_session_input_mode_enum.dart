//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'visual_session_input_mode_enum.g.dart';

class VisualSessionInputModeEnum extends EnumClass {

  /// * `try_on` - try_on * `shade_match` - shade_match * `barcode` - barcode * `ocr` - ocr * `visual_search` - visual_search * `skin_guidance` - skin_guidance
  @BuiltValueEnumConst(wireName: r'try_on')
  static const VisualSessionInputModeEnum tryOn = _$tryOn;
  /// * `try_on` - try_on * `shade_match` - shade_match * `barcode` - barcode * `ocr` - ocr * `visual_search` - visual_search * `skin_guidance` - skin_guidance
  @BuiltValueEnumConst(wireName: r'shade_match')
  static const VisualSessionInputModeEnum shadeMatch = _$shadeMatch;
  /// * `try_on` - try_on * `shade_match` - shade_match * `barcode` - barcode * `ocr` - ocr * `visual_search` - visual_search * `skin_guidance` - skin_guidance
  @BuiltValueEnumConst(wireName: r'barcode')
  static const VisualSessionInputModeEnum barcode = _$barcode;
  /// * `try_on` - try_on * `shade_match` - shade_match * `barcode` - barcode * `ocr` - ocr * `visual_search` - visual_search * `skin_guidance` - skin_guidance
  @BuiltValueEnumConst(wireName: r'ocr')
  static const VisualSessionInputModeEnum ocr = _$ocr;
  /// * `try_on` - try_on * `shade_match` - shade_match * `barcode` - barcode * `ocr` - ocr * `visual_search` - visual_search * `skin_guidance` - skin_guidance
  @BuiltValueEnumConst(wireName: r'visual_search')
  static const VisualSessionInputModeEnum visualSearch = _$visualSearch;
  /// * `try_on` - try_on * `shade_match` - shade_match * `barcode` - barcode * `ocr` - ocr * `visual_search` - visual_search * `skin_guidance` - skin_guidance
  @BuiltValueEnumConst(wireName: r'skin_guidance')
  static const VisualSessionInputModeEnum skinGuidance = _$skinGuidance;

  static Serializer<VisualSessionInputModeEnum> get serializer => _$visualSessionInputModeEnumSerializer;

  const VisualSessionInputModeEnum._(String name): super(name);

  static BuiltSet<VisualSessionInputModeEnum> get values => _$values;
  static VisualSessionInputModeEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class VisualSessionInputModeEnumMixin = Object with _$VisualSessionInputModeEnumMixin;
