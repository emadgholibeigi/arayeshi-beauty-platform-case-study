//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:arayeshi_api/src/model/entity_type_enum.dart';
import 'package:arayeshi_api/src/model/proposal_type_enum.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'proposal.g.dart';

/// Proposal
///
/// Properties:
/// * [entityType]
/// * [entityId]
/// * [proposalType]
/// * [requestedData]
/// * [evidenceUrls]
@BuiltValue()
abstract class Proposal implements Built<Proposal, ProposalBuilder> {
  @BuiltValueField(wireName: r'entity_type')
  EntityTypeEnum get entityType;
  // enum entityTypeEnum {  brand,  product,  sku,  };

  @BuiltValueField(wireName: r'entity_id')
  String? get entityId;

  @BuiltValueField(wireName: r'proposal_type')
  ProposalTypeEnum? get proposalType;
  // enum proposalTypeEnum {  correction,  new_brand,  new_product,  new_sku,  };

  @BuiltValueField(wireName: r'requested_data')
  JsonObject? get requestedData;

  @BuiltValueField(wireName: r'evidence_urls')
  BuiltList<String> get evidenceUrls;

  Proposal._();

  factory Proposal([void updates(ProposalBuilder b)]) = _$Proposal;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ProposalBuilder b) => b
      ..proposalType = ProposalTypeEnum.correction;

  @BuiltValueSerializer(custom: true)
  static Serializer<Proposal> get serializer => _$ProposalSerializer();
}

class _$ProposalSerializer implements PrimitiveSerializer<Proposal> {
  @override
  final Iterable<Type> types = const [Proposal, _$Proposal];

  @override
  final String wireName = r'Proposal';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    Proposal object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'entity_type';
    yield serializers.serialize(
      object.entityType,
      specifiedType: const FullType(EntityTypeEnum),
    );
    if (object.entityId != null) {
      yield r'entity_id';
      yield serializers.serialize(
        object.entityId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.proposalType != null) {
      yield r'proposal_type';
      yield serializers.serialize(
        object.proposalType,
        specifiedType: const FullType(ProposalTypeEnum),
      );
    }
    yield r'requested_data';
    yield object.requestedData == null ? null : serializers.serialize(
      object.requestedData,
      specifiedType: const FullType.nullable(JsonObject),
    );
    yield r'evidence_urls';
    yield serializers.serialize(
      object.evidenceUrls,
      specifiedType: const FullType(BuiltList, [FullType(String)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    Proposal object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ProposalBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'entity_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(EntityTypeEnum),
          ) as EntityTypeEnum;
          result.entityType = valueDes;
          break;
        case r'entity_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.entityId = valueDes;
          break;
        case r'proposal_type':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(ProposalTypeEnum),
          ) as ProposalTypeEnum?;
          if (valueDes == null) continue;
          result.proposalType = valueDes;
          break;
        case r'requested_data':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(JsonObject),
          ) as JsonObject?;
          if (valueDes == null) continue;
          result.requestedData = valueDes;
          break;
        case r'evidence_urls':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(String)]),
          ) as BuiltList<String>;
          result.evidenceUrls.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  Proposal deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ProposalBuilder();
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
