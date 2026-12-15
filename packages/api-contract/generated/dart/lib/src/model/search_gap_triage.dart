//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/gap_type_enum.dart';
import 'package:arayeshi_api/src/model/search_gap_status_enum.dart';
import 'package:arayeshi_api/src/model/discovery_severity_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'search_gap_triage.g.dart';

/// SearchGapTriage
///
/// Properties:
/// * [gapType]
/// * [status]
/// * [severity]
/// * [owner]
/// * [resolution]
/// * [linkedEntityType]
/// * [linkedEntityId]
@BuiltValue()
abstract class SearchGapTriage implements Built<SearchGapTriage, SearchGapTriageBuilder> {
  @BuiltValueField(wireName: r'gap_type')
  GapTypeEnum get gapType;
  // enum gapTypeEnum {  unclassified,  synonym,  catalog,  sourcing,  invalid,  };

  @BuiltValueField(wireName: r'status')
  SearchGapStatusEnum get status;
  // enum statusEnum {  open,  triaged,  resolved,  dismissed,  };

  @BuiltValueField(wireName: r'severity')
  DiscoverySeverityEnum get severity;
  // enum severityEnum {  low,  medium,  high,  critical,  };

  @BuiltValueField(wireName: r'owner')
  String? get owner;

  @BuiltValueField(wireName: r'resolution')
  String? get resolution;

  @BuiltValueField(wireName: r'linked_entity_type')
  String? get linkedEntityType;

  @BuiltValueField(wireName: r'linked_entity_id')
  String? get linkedEntityId;

  SearchGapTriage._();

  factory SearchGapTriage([void updates(SearchGapTriageBuilder b)]) = _$SearchGapTriage;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(SearchGapTriageBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<SearchGapTriage> get serializer => _$SearchGapTriageSerializer();
}

class _$SearchGapTriageSerializer implements PrimitiveSerializer<SearchGapTriage> {
  @override
  final Iterable<Type> types = const [SearchGapTriage, _$SearchGapTriage];

  @override
  final String wireName = r'SearchGapTriage';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    SearchGapTriage object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'gap_type';
    yield serializers.serialize(
      object.gapType,
      specifiedType: const FullType(GapTypeEnum),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(SearchGapStatusEnum),
    );
    yield r'severity';
    yield serializers.serialize(
      object.severity,
      specifiedType: const FullType(DiscoverySeverityEnum),
    );
    if (object.owner != null) {
      yield r'owner';
      yield serializers.serialize(
        object.owner,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.resolution != null) {
      yield r'resolution';
      yield serializers.serialize(
        object.resolution,
        specifiedType: const FullType(String),
      );
    }
    if (object.linkedEntityType != null) {
      yield r'linked_entity_type';
      yield serializers.serialize(
        object.linkedEntityType,
        specifiedType: const FullType(String),
      );
    }
    if (object.linkedEntityId != null) {
      yield r'linked_entity_id';
      yield serializers.serialize(
        object.linkedEntityId,
        specifiedType: const FullType.nullable(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    SearchGapTriage object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required SearchGapTriageBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'gap_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(GapTypeEnum),
          ) as GapTypeEnum;
          result.gapType = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SearchGapStatusEnum),
          ) as SearchGapStatusEnum;
          result.status = valueDes;
          break;
        case r'severity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(DiscoverySeverityEnum),
          ) as DiscoverySeverityEnum;
          result.severity = valueDes;
          break;
        case r'owner':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.owner = valueDes;
          break;
        case r'resolution':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.resolution = valueDes;
          break;
        case r'linked_entity_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.linkedEntityType = valueDes;
          break;
        case r'linked_entity_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.linkedEntityId = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  SearchGapTriage deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = SearchGapTriageBuilder();
    final serializedList = (serialized as Iterable<Object?>).toList();
    final unhandled = <Object?>[];
    _deserializeProperties(
      serializers,
      serialized,
      specifiedType: specifiedType,
      serializedList: serializedList,
      unhandled: unhandled,
      result: result,
    );
    return result.build();
  }
}
