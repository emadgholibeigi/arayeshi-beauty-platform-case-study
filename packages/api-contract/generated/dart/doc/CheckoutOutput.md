# arayeshi_api.model.CheckoutOutput

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**cartId** | **String** |  |
**status** | **String** |  |
**currency** | **String** |  |
**quoteVersion** | **int** |  |
**calculationVersion** | **String** |  |
**expiresAt** | [**DateTime**](DateTime.md) |  |
**changes** | [**BuiltList&lt;BuiltMap&lt;String, JsonObject?&gt;&gt;**](BuiltMap.md) |  |
**changesAccepted** | **bool** |  |
**shippingSelections** | [**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md) |  |
**totals** | [**CheckoutTotals**](CheckoutTotals.md) |  |
**lines** | [**BuiltList&lt;CheckoutLineOutput&gt;**](CheckoutLineOutput.md) |  |
**consents** | [**BuiltList&lt;CheckoutConsentOutput&gt;**](CheckoutConsentOutput.md) |  |
**destination** | [**DestinationOutput**](DestinationOutput.md) |  | [optional]

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
