//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'content_entry_kind_enum.g.dart';

class ContentEntryKindEnum extends EnumClass {

  /// * `guide` - Guide * `faq` - FAQ * `glossary` - Glossary * `collection` - Editorial collection * `landing` - Landing page
  @BuiltValueEnumConst(wireName: r'guide')
  static const ContentEntryKindEnum guide = _$guide;
  /// * `guide` - Guide * `faq` - FAQ * `glossary` - Glossary * `collection` - Editorial collection * `landing` - Landing page
  @BuiltValueEnumConst(wireName: r'faq')
  static const ContentEntryKindEnum faq = _$faq;
  /// * `guide` - Guide * `faq` - FAQ * `glossary` - Glossary * `collection` - Editorial collection * `landing` - Landing page
  @BuiltValueEnumConst(wireName: r'glossary')
  static const ContentEntryKindEnum glossary = _$glossary;
  /// * `guide` - Guide * `faq` - FAQ * `glossary` - Glossary * `collection` - Editorial collection * `landing` - Landing page
  @BuiltValueEnumConst(wireName: r'collection')
  static const ContentEntryKindEnum collection = _$collection;
  /// * `guide` - Guide * `faq` - FAQ * `glossary` - Glossary * `collection` - Editorial collection * `landing` - Landing page
  @BuiltValueEnumConst(wireName: r'landing')
  static const ContentEntryKindEnum landing = _$landing;

  static Serializer<ContentEntryKindEnum> get serializer => _$contentEntryKindEnumSerializer;

  const ContentEntryKindEnum._(String name): super(name);

  static BuiltSet<ContentEntryKindEnum> get values => _$values;
  static ContentEntryKindEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ContentEntryKindEnumMixin = Object with _$ContentEntryKindEnumMixin;
