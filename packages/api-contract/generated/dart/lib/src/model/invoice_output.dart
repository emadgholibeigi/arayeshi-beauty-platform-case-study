//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'invoice_output.g.dart';

/// InvoiceOutput
///
/// Properties:
/// * [number]
/// * [status]
/// * [contentHash]
@BuiltValue()
abstract class InvoiceOutput implements Built<InvoiceOutput, InvoiceOutputBuilder> {
  @BuiltValueField(wireName: r'number')
  String get number;

  @BuiltValueField(wireName: r'status')
  String get status;

  @BuiltValueField(wireName: r'content_hash')
  String get contentHash;

  InvoiceOutput._();

  factory InvoiceOutput([void updates(InvoiceOutputBuilder b)]) = _$InvoiceOutput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(InvoiceOutputBuilder b) => b;

  @BuiltValueSerializer(custom: true)
  static Serializer<InvoiceOutput> get serializer => _$InvoiceOutputSerializer();
}

class _$InvoiceOutputSerializer implements PrimitiveSerializer<InvoiceOutput> {
  @override
  final Iterable<Type> types = const [InvoiceOutput, _$InvoiceOutput];

  @override
  final String wireName = r'InvoiceOutput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    InvoiceOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'number';
    yield serializers.serialize(
      object.number,
      specifiedType: const FullType(String),
    );
    yield r'status';
    yield serializers.serialize(
      object.status,
      specifiedType: const FullType(String),
    );
    yield r'content_hash';
    yield serializers.serialize(
      object.contentHash,
      specifiedType: const FullType(String),
    );
  }

  @override
  Object serialize(
    Serializers serializers,
    InvoiceOutput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required InvoiceOutputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'number':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.number = valueDes;
          break;
        case r'status':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.status = valueDes;
          break;
        case r'content_hash':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.contentHash = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  InvoiceOutput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = InvoiceOutputBuilder();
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
