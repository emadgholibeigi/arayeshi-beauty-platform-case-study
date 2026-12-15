//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_collection/built_collection.dart';
import 'package:built_value/json_object.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'return_dispute_resolution.g.dart';

/// ReturnDisputeResolution
///
/// Properties:
/// * [resolutionCode]
/// * [resolutionNote]
/// * [impactSnapshot]
@BuiltValue()
abstract class ReturnDisputeResolution implements Built<ReturnDisputeResolution, ReturnDisputeResolutionBuilder> {
  @BuiltValueField(wireName: r'resolution_code')
  String get resolutionCode;

  @BuiltValueField(wireName: r'resolution_note')
  String get resolutionNote;

  @BuiltValueField(wireName: r'impact_snapshot')
  BuiltMap<String, JsonObject?> get impactSnapshot;

  ReturnDisputeResolution._();

  factory ReturnDisputeResolution([void updates(ReturnDisputeResolutionBuilder b)]) = _$ReturnDisputeResolution;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReturnDisputeResolutionBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReturnDisputeResolution> get serializer => _$ReturnDisputeResolutionSerializer();
}

class _$ReturnDisputeResolutionSerializer implements PrimitiveSerializer<ReturnDisputeResolution> {
  @override
  final Iterable<Type> types = const [ReturnDisputeResolution, _$ReturnDisputeResolution];

  @override
  final String wireName = r'ReturnDisputeResolution';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReturnDisputeResolution object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'resolution_code';
    yield serializers.serialize(
      object.resolutionCode,
      specifiedType: const FullType(String),
    );
    yield r'resolution_note';
    yield serializers.serialize(
      object.resolutionNote,
      specifiedType: const FullType(String),
    );
    yield r'impact_snapshot';
    yield serializers.serialize(
      object.impactSnapshot,
      specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ReturnDisputeResolution object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReturnDisputeResolutionBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'resolution_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.resolutionCode = valueDes;
          break;
        case r'resolution_note':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.resolutionNote = valueDes;
          break;
        case r'impact_snapshot':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltMap, [FullType(String), FullType.nullable(JsonObject)]),
          ) as BuiltMap<String, JsonObject?>;
          result.impactSnapshot.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ReturnDisputeResolution deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReturnDisputeResolutionBuilder();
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
