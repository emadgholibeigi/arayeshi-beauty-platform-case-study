//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/experience_input_kind_enum.dart';
import 'package:arayeshi_api/src/model/engagement_severity_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'experience_input.g.dart';

/// ExperienceInput
///
/// Properties:
/// * [skuId]
/// * [orderLineId]
/// * [routineId]
/// * [consentId]
/// * [kind]
/// * [severity]
/// * [notes]
@BuiltValue()
abstract class ExperienceInput implements Built<ExperienceInput, ExperienceInputBuilder> {
  @BuiltValueField(wireName: r'sku_id')
  String get skuId;

  @BuiltValueField(wireName: r'order_line_id')
  String? get orderLineId;

  @BuiltValueField(wireName: r'routine_id')
  String? get routineId;

  @BuiltValueField(wireName: r'consent_id')
  String get consentId;

  @BuiltValueField(wireName: r'kind')
  ExperienceInputKindEnum get kind;
  // enum kindEnum {  progress,  adverse_reaction,  safety_concern,  packaging_damage,  };

  @BuiltValueField(wireName: r'severity')
  EngagementSeverityEnum get severity;
  // enum severityEnum {  low,  normal,  high,  critical,  };

  @BuiltValueField(wireName: r'notes')
  String get notes;

  ExperienceInput._();

  factory ExperienceInput([void updates(ExperienceInputBuilder b)]) = _$ExperienceInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ExperienceInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ExperienceInput> get serializer => _$ExperienceInputSerializer();
}

class _$ExperienceInputSerializer implements PrimitiveSerializer<ExperienceInput> {
  @override
  final Iterable<Type> types = const [ExperienceInput, _$ExperienceInput];

  @override
  final String wireName = r'ExperienceInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ExperienceInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'sku_id';
    yield serializers.serialize(
      object.skuId,
      specifiedType: const FullType(String),
    );
    if (object.orderLineId != null) {
      yield r'order_line_id';
      yield serializers.serialize(
        object.orderLineId,
        specifiedType: const FullType.nullable(String),
      );
    }
    if (object.routineId != null) {
      yield r'routine_id';
      yield serializers.serialize(
        object.routineId,
        specifiedType: const FullType.nullable(String),
      );
    }
    yield r'consent_id';
    yield serializers.serialize(
      object.consentId,
      specifiedType: const FullType(String),
    );
    yield r'kind';
    yield serializers.serialize(
      object.kind,
      specifiedType: const FullType(ExperienceInputKindEnum),
    );
    yield r'severity';
    yield serializers.serialize(
      object.severity,
      specifiedType: const FullType(EngagementSeverityEnum),
    );
    yield r'notes';
    yield serializers.serialize(
      object.notes,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ExperienceInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ExperienceInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'sku_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.skuId = valueDes;
          break;
        case r'order_line_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.orderLineId = valueDes;
          break;
        case r'routine_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.routineId = valueDes;
          break;
        case r'consent_id':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.consentId = valueDes;
          break;
        case r'kind':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ExperienceInputKindEnum),
          ) as ExperienceInputKindEnum;
          result.kind = valueDes;
          break;
        case r'severity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(EngagementSeverityEnum),
          ) as EngagementSeverityEnum;
          result.severity = valueDes;
          break;
        case r'notes':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.notes = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ExperienceInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ExperienceInputBuilder();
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
