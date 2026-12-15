# arayeshi_api.model.OrderOutput

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**publicNumber** | **String** |  |
**status** | **String** |  |
**currency** | **String** |  |
**placedAt** | [**DateTime**](DateTime.md) |  |
**totals** | [**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md) |  |
**invoice** | [**InvoiceOutput**](InvoiceOutput.md) |  |
**giftReceipt** | [**GiftReceiptOutput**](GiftReceiptOutput.md) |  |
**sellerOrders** | [**BuiltList&lt;SellerOrderOutput&gt;**](SellerOrderOutput.md) |  |
**timeline** | [**BuiltList&lt;TimelineOutput&gt;**](TimelineOutput.md) |  |
**phaseBoundary** | **String** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
