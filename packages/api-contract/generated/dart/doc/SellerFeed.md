# arayeshi_api.model.SellerFeed

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**createdAt** | [**DateTime**](DateTime.md) |  |
**updatedAt** | [**DateTime**](DateTime.md) |  |
**name** | **String** |  |
**kind** | [**SellerFeedKindEnum**](SellerFeedKindEnum.md) |  |
**status** | [**SellerFeedStatusEnum**](SellerFeedStatusEnum.md) |  | [optional]
**mapping** | [**JsonObject**](.md) |  | [optional]
**endpointHost** | **String** |  | [optional]
**freshnessSlaMinutes** | **int** |  | [optional]
**lastSuccessAt** | [**DateTime**](DateTime.md) |  |
**consecutiveFailures** | **int** |  |
**seller** | **String** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
