# arayeshi_api.model.CheckoutInput

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | [**CommerceAddress**](CommerceAddress.md) |  |
**shippingSelections** | [**BuiltMap&lt;String, BuiltMap&lt;String, JsonObject?&gt;&gt;**](BuiltMap.md) |  | [optional]
**couponCode** | **String** |  | [optional]
**ageConfirmed** | **bool** |  | [optional] [default to false]
**acceptChanges** | **bool** |  | [optional] [default to false]
**gift** | [**GiftInput**](GiftInput.md) |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
