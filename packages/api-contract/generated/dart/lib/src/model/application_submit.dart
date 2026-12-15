//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'application_submit.g.dart';

/// ApplicationSubmit
///
/// Properties:
/// * [contractAccepted]
@BuiltValue()
abstract class ApplicationSubmit implements Built<ApplicationSubmit, ApplicationSubmitBuilder> {
  @BuiltValueField(wireName: r'contract_accepted')
  bool get contractAccepted;

  ApplicationSubmit._();

  factory ApplicationSubmit([void updates(ApplicationSubmitBuilder b)]) = _$ApplicationSubmit;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(ApplicationSubmitBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<ApplicationSubmit> get serializer => _$ApplicationSubmitSerializer();
}

class _$ApplicationSubmitSerializer implements PrimitiveSerializer<ApplicationSubmit> {
  @override
  final Iterable<Type> types = const [ApplicationSubmit, _$ApplicationSubmit];

  @override
  final String wireName = r'ApplicationSubmit';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    ApplicationSubmit object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'contract_accepted';
    yield serializers.serialize(
      object.contractAccepted,
      specifiedType: const FullType(bool),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    ApplicationSubmit object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required ApplicationSubmitBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'contract_accepted':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(bool),
          ) as bool;
          result.contractAccepted = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  ApplicationSubmit deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = ApplicationSubmitBuilder();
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
