# arayeshi_api.model.Offer

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**sellerName** | **String** |  |
**skuCode** | **String** |  |
**skuName** | **String** |  |
**warehouseName** | **String** |  |
**createdAt** | [**DateTime**](DateTime.md) |  |
**updatedAt** | [**DateTime**](DateTime.md) |  |
**salesChannel** | **String** |  | [default to 'marketplace']
**status** | [**OfferStatusEnum**](OfferStatusEnum.md) |  |
**leadTimeHours** | **int** |  | [optional]
**minOrderQuantity** | **int** |  | [optional]
**maxOrderQuantity** | **int** |  | [optional]
**authenticityPolicy** | **String** |  |
**returnPolicy** | **String** |  |
**warrantyText** | **String** |  | [optional]
**sourceLabel** | **String** |  |
**sourceTimestamp** | [**DateTime**](DateTime.md) |  |
**freshnessExpiresAt** | [**DateTime**](DateTime.md) |  |
**suspensionReason** | **String** |  |
**reviewedAt** | [**DateTime**](DateTime.md) |  |
**lockVersion** | **int** |  |
**seller** | **String** |  |
**sku** | **String** |  |
**warehouse** | **String** |  |
**createdBy** | **String** |  |
**reviewedBy** | **String** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
