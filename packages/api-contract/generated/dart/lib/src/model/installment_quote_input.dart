//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'installment_quote_input.g.dart';

/// InstallmentQuoteInput
///
/// Properties:
/// * [amountMinor]
/// * [currency]
@BuiltValue()
abstract class InstallmentQuoteInput implements Built<InstallmentQuoteInput, InstallmentQuoteInputBuilder> {
  @BuiltValueField(wireName: r'amount_minor')
  int get amountMinor;

  @BuiltValueField(wireName: r'currency')
  String? get currency;

  InstallmentQuoteInput._();

  factory InstallmentQuoteInput([void updates(InstallmentQuoteInputBuilder b)]) = _$InstallmentQuoteInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(InstallmentQuoteInputBuilder b) => b
      ..currency = 'IRR';

  @BuiltValueSerializer(custom: true)
  static Serializer<InstallmentQuoteInput> get serializer => _$InstallmentQuoteInputSerializer();
}

class _$InstallmentQuoteInputSerializer implements PrimitiveSerializer<InstallmentQuoteInput> {
  @override
  final Iterable<Type> types = const [InstallmentQuoteInput, _$InstallmentQuoteInput];

  @override
  final String wireName = r'InstallmentQuoteInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    InstallmentQuoteInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'amount_minor';
    yield serializers.serialize(
      object.amountMinor,
      specifiedType: const FullType(int),
    );
    if (object.currency != null) {
      yield r'currency';
      yield serializers.serialize(
        object.currency,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    InstallmentQuoteInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required InstallmentQuoteInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'amount_minor':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(int),
          ) as int;
          result.amountMinor = valueDes;
          break;
        case r'currency':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.currency = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  InstallmentQuoteInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = InstallmentQuoteInputBuilder();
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
