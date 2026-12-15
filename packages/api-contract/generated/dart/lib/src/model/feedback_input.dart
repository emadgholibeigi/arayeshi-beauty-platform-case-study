//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/engagement_severity_enum.dart';
import 'package:arayeshi_api/src/model/source_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'feedback_input.g.dart';

/// FeedbackInput
///
/// Properties:
/// * [source_]
/// * [category]
/// * [body]
/// * [severity]
/// * [segment]
@BuiltValue()
abstract class FeedbackInput implements Built<FeedbackInput, FeedbackInputBuilder> {
  @BuiltValueField(wireName: r'source')
  SourceEnum get source_;
  // enum source_Enum {  in_product,  support,  review,  search,  return,  consultation,  sourcing,  };

  @BuiltValueField(wireName: r'category')
  String get category;

  @BuiltValueField(wireName: r'body')
  String get body;

  @BuiltValueField(wireName: r'severity')
  EngagementSeverityEnum get severity;
  // enum severityEnum {  low,  normal,  high,  critical,  };

  @BuiltValueField(wireName: r'segment')
  String? get segment;

  FeedbackInput._();

  factory FeedbackInput([void updates(FeedbackInputBuilder b)]) = _$FeedbackInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(FeedbackInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<FeedbackInput> get serializer => _$FeedbackInputSerializer();
}

class _$FeedbackInputSerializer implements PrimitiveSerializer<FeedbackInput> {
  @override
  final Iterable<Type> types = const [FeedbackInput, _$FeedbackInput];

  @override
  final String wireName = r'FeedbackInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    FeedbackInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'source';
    yield serializers.serialize(
      object.source_,
      specifiedType: const FullType(SourceEnum),
    );
    yield r'category';
    yield serializers.serialize(
      object.category,
      specifiedType: const FullType(String),
    );
    yield r'body';
    yield serializers.serialize(
      object.body,
      specifiedType: const FullType(String),
    );
    yield r'severity';
    yield serializers.serialize(
      object.severity,
      specifiedType: const FullType(EngagementSeverityEnum),
    );
    if (object.segment != null) {
      yield r'segment';
      yield serializers.serialize(
        object.segment,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    FeedbackInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required FeedbackInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'source':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SourceEnum),
          ) as SourceEnum;
          result.source_ = valueDes;
          break;
        case r'category':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.category = valueDes;
          break;
        case r'body':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.body = valueDes;
          break;
        case r'severity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(EngagementSeverityEnum),
          ) as EngagementSeverityEnum;
          result.severity = valueDes;
          break;
        case r'segment':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.segment = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  FeedbackInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = FeedbackInputBuilder();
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
