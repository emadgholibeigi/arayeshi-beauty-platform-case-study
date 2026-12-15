//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/waitlist_item_output.dart';
import 'package:built_collection/built_collection.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'waitlist_list_output.g.dart';

/// WaitlistListOutput
///
/// Properties:
/// * [results]
@BuiltValue()
abstract class WaitlistListOutput implements Built<WaitlistListOutput, WaitlistListOutputBuilder> {
  @BuiltValueField(wireName: r'results')
  BuiltList<WaitlistItemOutput> get results;

  WaitlistListOutput._();

  factory WaitlistListOutput([void updates(WaitlistListOutputBuilder b)]) = _$WaitlistListOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(WaitlistListOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<WaitlistListOutput> get serializer => _$WaitlistListOutputSerializer();
}

class _$WaitlistListOutputSerializer implements PrimitiveSerializer<WaitlistListOutput> {
  @override
  final Iterable<Type> types = const [WaitlistListOutput, _$WaitlistListOutput];

  @override
  final String wireName = r'WaitlistListOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    WaitlistListOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'results';
    yield serializers.serialize(
      object.results,
      specifiedType: const FullType(BuiltList, [FullType(WaitlistItemOutput)]),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    WaitlistListOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required WaitlistListOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'results':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(BuiltList, [FullType(WaitlistItemOutput)]),
          ) as BuiltList<WaitlistItemOutput>;
          result.results.replace(valueDes);
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  WaitlistListOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = WaitlistListOutputBuilder();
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
