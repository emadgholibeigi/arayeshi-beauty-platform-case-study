//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'content_revision_state_enum.g.dart';

class ContentRevisionStateEnum extends EnumClass {

  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'draft')
  static const ContentRevisionStateEnum draft = _$draft;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'in_review')
  static const ContentRevisionStateEnum inReview = _$inReview;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'changes_requested')
  static const ContentRevisionStateEnum changesRequested = _$changesRequested;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'approved')
  static const ContentRevisionStateEnum approved = _$approved;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'published')
  static const ContentRevisionStateEnum published = _$published;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'superseded')
  static const ContentRevisionStateEnum superseded = _$superseded;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'suspended')
  static const ContentRevisionStateEnum suspended = _$suspended;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'archived')
  static const ContentRevisionStateEnum archived = _$archived;

  static Serializer<ContentRevisionStateEnum> get serializer => _$contentRevisionStateEnumSerializer;

  const ContentRevisionStateEnum._(String name): super(name);

  static BuiltSet<ContentRevisionStateEnum> get values => _$values;
  static ContentRevisionStateEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class ContentRevisionStateEnumMixin = Object with _$ContentRevisionStateEnumMixin;
