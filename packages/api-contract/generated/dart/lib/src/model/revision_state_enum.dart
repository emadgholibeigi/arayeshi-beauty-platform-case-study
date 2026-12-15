//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'revision_state_enum.g.dart';

class RevisionStateEnum extends EnumClass {

  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'draft')
  static const RevisionStateEnum draft = _$draft;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'in_review')
  static const RevisionStateEnum inReview = _$inReview;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'changes_requested')
  static const RevisionStateEnum changesRequested = _$changesRequested;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'approved')
  static const RevisionStateEnum approved = _$approved;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'scheduled')
  static const RevisionStateEnum scheduled = _$scheduled;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'published')
  static const RevisionStateEnum published = _$published;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'superseded')
  static const RevisionStateEnum superseded = _$superseded;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'suspended')
  static const RevisionStateEnum suspended = _$suspended;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'archived')
  static const RevisionStateEnum archived = _$archived;

  static Serializer<RevisionStateEnum> get serializer => _$revisionStateEnumSerializer;

  const RevisionStateEnum._(String name): super(name);

  static BuiltSet<RevisionStateEnum> get values => _$values;
  static RevisionStateEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class RevisionStateEnumMixin = Object with _$RevisionStateEnumMixin;
