//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/reason_code_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'report_input.g.dart';

/// ReportInput
///
/// Properties:
/// * [reasonCode]
/// * [details]
@BuiltValue()
abstract class ReportInput implements Built<ReportInput, ReportInputBuilder> {
  @BuiltValueField(wireName: r'reason_code')
  ReasonCodeEnum get reasonCode;
  // enum reasonCodeEnum {  abuse,  pii,  advertising,  medical_claim,  illegal,  fake,  };

  @BuiltValueField(wireName: r'details')
  String? get details;

  ReportInput._();

  factory ReportInput([void updates(ReportInputBuilder b)]) = _$ReportInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ReportInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ReportInput> get serializer => _$ReportInputSerializer();
}

class _$ReportInputSerializer implements PrimitiveSerializer<ReportInput> {
  @override
  final Iterable<Type> types = const [ReportInput, _$ReportInput];

  @override
  final String wireName = r'ReportInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ReportInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'reason_code';
    yield serializers.serialize(
      object.reasonCode,
      specifiedType: const FullType(ReasonCodeEnum),
    );
    if (object.details != null) {
      yield r'details';
      yield serializers.serialize(
        object.details,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    ReportInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ReportInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'reason_code':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(ReasonCodeEnum),
          ) as ReasonCodeEnum;
          result.reasonCode = valueDes;
          break;
        case r'details':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.details = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ReportInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ReportInputBuilder();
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
