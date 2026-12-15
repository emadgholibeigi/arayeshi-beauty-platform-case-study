//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'state_enum.g.dart';

class StateEnum extends EnumClass {

  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'draft')
  static const StateEnum draft = _$draft;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'in_review')
  static const StateEnum inReview = _$inReview;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'changes_requested')
  static const StateEnum changesRequested = _$changesRequested;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'approved')
  static const StateEnum approved = _$approved;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'scheduled')
  static const StateEnum scheduled = _$scheduled;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'published')
  static const StateEnum published = _$published;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'superseded')
  static const StateEnum superseded = _$superseded;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'suspended')
  static const StateEnum suspended = _$suspended;
  /// * `draft` - Draft * `in_review` - In review * `changes_requested` - Changes requested * `approved` - Approved * `scheduled` - Scheduled * `published` - Published * `superseded` - Superseded * `suspended` - Suspended * `archived` - Archived
  @BuiltValueEnumConst(wireName: r'archived')
  static const StateEnum archived = _$archived;

  static Serializer<StateEnum> get serializer => _$stateEnumSerializer;

  const StateEnum._(String name): super(name);

  static BuiltSet<StateEnum> get values => _$values;
  static StateEnum valueOf(String name) => _$valueOf(name);
}

/// Optionally, enum_class can generate a mixin to go with your enum for use
/// with Angular. It exposes your enum constants as getters. So, if you mix it
/// in to your Dart component class, the values become available to the
/// corresponding Angular template.
///
/// Trigger mixin generation by writing a line like this one next to your enum.
abstract class StateEnumMixin = Object with _$StateEnumMixin;
