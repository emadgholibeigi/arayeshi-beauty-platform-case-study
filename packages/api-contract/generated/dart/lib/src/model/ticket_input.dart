//
// AUTO-GENERATED FILE, DO NOT MODIFY!
//

// ignore_for_file: unused_element
import 'package:arayeshi_api/src/model/support_channel_enum.dart';
import 'package:arayeshi_api/src/model/support_severity_enum.dart';
import 'package:arayeshi_api/src/model/category_enum.dart';
import 'package:built_value/built_value.dart';
import 'package:built_value/serializer.dart';

part 'ticket_input.g.dart';

/// TicketInput
///
/// Properties:
/// * [category]
/// * [severity]
/// * [subject]
/// * [message]
/// * [channel]
/// * [orderPublicNumber]
@BuiltValue()
abstract class TicketInput implements Built<TicketInput, TicketInputBuilder> {
  @BuiltValueField(wireName: r'category')
  CategoryEnum get category;
  // enum categoryEnum {  order,  payment,  shipping,  return,  product,  authenticity,  account,  seller,  finance,  sourcing,  technical,  privacy,  };

  @BuiltValueField(wireName: r'severity')
  SupportSeverityEnum get severity;
  // enum severityEnum {  low,  normal,  high,  urgent,  };

  @BuiltValueField(wireName: r'subject')
  String get subject;

  @BuiltValueField(wireName: r'message')
  String get message;

  @BuiltValueField(wireName: r'channel')
  SupportChannelEnum? get channel;
  // enum channelEnum {  in_app,  chat,  email,  phone,  telegram,  };

  @BuiltValueField(wireName: r'order_public_number')
  String? get orderPublicNumber;

  TicketInput._();

  factory TicketInput([void updates(TicketInputBuilder b)]) = _$TicketInput;

  @BuiltValueHook(initializeBuilder: true)
  static void _defaults(TicketInputBuilder b) => b
      ..channel = SupportChannelEnum.inApp;

  @BuiltValueSerializer(custom: true)
  static Serializer<TicketInput> get serializer => _$TicketInputSerializer();
}

class _$TicketInputSerializer implements PrimitiveSerializer<TicketInput> {
  @override
  final Iterable<Type> types = const [TicketInput, _$TicketInput];

  @override
  final String wireName = r'TicketInput';

  Iterable<Object?> _serializeProperties(
    Serializers serializers,
    TicketInput object, {
    FullType specifiedType = FullType.unspecified,
  }) sync* {
    yield r'category';
    yield serializers.serialize(
      object.category,
      specifiedType: const FullType(CategoryEnum),
    );
    yield r'severity';
    yield serializers.serialize(
      object.severity,
      specifiedType: const FullType(SupportSeverityEnum),
    );
    yield r'subject';
    yield serializers.serialize(
      object.subject,
      specifiedType: const FullType(String),
    );
    yield r'message';
    yield serializers.serialize(
      object.message,
      specifiedType: const FullType(String),
    );
    if (object.channel != null) {
      yield r'channel';
      yield serializers.serialize(
        object.channel,
        specifiedType: const FullType(SupportChannelEnum),
      );
    }
    if (object.orderPublicNumber != null) {
      yield r'order_public_number';
      yield serializers.serialize(
        object.orderPublicNumber,
        specifiedType: const FullType(String),
      );
    }
  }

  @override
  Object serialize(
    Serializers serializers,
    TicketInput object, {
    FullType specifiedType = FullType.unspecified,
  }) {
    return _serializeProperties(serializers, object, specifiedType: specifiedType).toList();
  }

  void _deserializeProperties(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
    required List<Object?> serializedList,
    required TicketInputBuilder result,
    required List<Object?> unhandled,
  }) {
    for (var i = 0; i < serializedList.length; i += 2) {
      final key = serializedList[i] as String;
      final value = serializedList[i + 1];
      switch (key) {
        case r'category':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(CategoryEnum),
          ) as CategoryEnum;
          result.category = valueDes;
          break;
        case r'severity':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(SupportSeverityEnum),
          ) as SupportSeverityEnum;
          result.severity = valueDes;
          break;
        case r'subject':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.subject = valueDes;
          break;
        case r'message':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType(String),
          ) as String;
          result.message = valueDes;
          break;
        case r'channel':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(SupportChannelEnum),
          ) as SupportChannelEnum?;
          if (valueDes == null) continue;
          result.channel = valueDes;
          break;
        case r'order_public_number':
          final valueDes = serializers.deserialize(
            value,
            specifiedType: const FullType.nullable(String),
          ) as String?;
          if (valueDes == null) continue;
          result.orderPublicNumber = valueDes;
          break;
        default:
          unhandled.add(key);
          unhandled.add(value);
          break;
      }
    }
  }

  @override
  TicketInput deserialize(
    Serializers serializers,
    Object serialized, {
    FullType specifiedType = FullType.unspecified,
  }) {
    final result = TicketInputBuilder();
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
