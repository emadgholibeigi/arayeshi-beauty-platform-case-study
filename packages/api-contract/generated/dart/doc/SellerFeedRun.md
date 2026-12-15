# arayeshi_api.model.SellerFeedRun

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**idempotencyKey** | **String** |  |
**status** | [**SellerFeedRunStatusEnum**](SellerFeedRunStatusEnum.md) |  |
**receivedRows** | **int** |  |
**appliedRows** | **int** |  |
**gapRows** | **int** |  |
**errorRows** | **int** |  |
**checksumSha256** | **String** |  |
**sourceTimestamp** | [**DateTime**](DateTime.md) |  |
**errors** | [**JsonObject**](.md) |  |
**startedAt** | [**DateTime**](DateTime.md) |  |
**completedAt** | [**DateTime**](DateTime.md) |  |
**feed** | **String** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
