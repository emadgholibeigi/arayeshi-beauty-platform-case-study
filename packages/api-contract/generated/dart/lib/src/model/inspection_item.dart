//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/inspection_item_outcome_enum.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'inspection_item.g.dart';

/// InspectionItem
///
/// Properties:
/// * [returnItemId]
/// * [outcome]
/// * [evidence]
@BuiltValue()
abstract class InspectionItem implements Built<InspectionItem, InspectionItemBuilder> {
  @BuiltValueField(wireName: r'return_item_id')
  String get returnItemId;

  @BuiltValueField(wireName: r'outcome')
  InspectionItemOutcomeEnum get outcome;
  // enum outcomeEnum {  restock,  damaged,  counterfeit_suspected,  customer_damage,  dispose,  };

  @BuiltValueField(wireName: r'evidence')
  BuiltList<BuiltMap<String, JsonObject?>>? get evidence;

  InspectionItem._();

  factory InspectionItem([void updates(InspectionItemBuilder b)]) = _$InspectionItem;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(InspectionItemBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<InspectionItem> get serializer => _$InspectionItemSerializer();
}

class _$InspectionItemSerializer implements PrimitiveSerializer<InspectionItem> {
  @override
  final Iterable<Type> types = const [InspectionItem, _$InspectionItem];

  @override
  final String wireName = r'InspectionItem';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    InspectionItem object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'return_item_id';
    yield serializers.serialize(
      object.returnItemId,
      specifiedType: const FullType(String),
    );
    yield r'outcome';
    yield serializers.serialize(
      object.outcome,
      specifiedType: const FullType(InspectionItemOutcomeEnum),
    );
    if (object.evidence != null) {
      yield r'evidence';
      yield serializers.serialize(
        object.evidence,
        specifiedType: const FullType(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    InspectionItem object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required InspectionItemBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'return_item_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.returnItemId = valueDes;
          break;
        case r'outcome':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(InspectionItemOutcomeEnum),
          ) as InspectionItemOutcomeEnum;
          result.outcome = valueDes;
          break;
        case r'evidence':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(BuiltList, [FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)])]),
          ) as BuiltList<BuiltMap<String, JsonObject?>>?;
          if (valueDes == null) continue;
          result.evidence.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  InspectionItem deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = InspectionItemBuilder();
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
