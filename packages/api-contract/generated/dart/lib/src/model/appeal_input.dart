//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'appeal_input.g.dart';

/// AppealInput
///
/// Properties:
/// * [reason]
@BuiltValue()
abstract class AppealInput implements Built<AppealInput, AppealInputBuilder> {
  @BuiltValueField(wireName: r'reason')
  String get reason;

  AppealInput._();

  factory AppealInput([void updates(AppealInputBuilder b)]) = _$AppealInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(AppealInputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<AppealInput> get serializer => _$AppealInputSerializer();
}

class _$AppealInputSerializer implements PrimitiveSerializer<AppealInput> {
  @override
  final Iterable<Type> types = const [AppealInput, _$AppealInput];

  @override
  final String wireName = r'AppealInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    AppealInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'reason';
    yield serializers.serialize(
      object.reason,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    AppealInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required AppealInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'reason':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.reason = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  AppealInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = AppealInputBuilder();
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
