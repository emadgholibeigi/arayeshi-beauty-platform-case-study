# arayeshi_api.model.ImportBatch

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**connector** | **String** |  |
**mode** | [**ImportBatchModeEnum**](ImportBatchModeEnum.md) |  | [optional]
**status** | [**ImportBatchStatusEnum**](ImportBatchStatusEnum.md) |  | [optional]
**filename** | **String** |  | [optional]
**checksumSha256** | **String** |  |
**totalRows** | **int** |  | [optional]
**validRows** | **int** |  | [optional]
**warningRows** | **int** |  | [optional]
**errorRows** | **int** |  | [optional]
**initiatedBy** | **String** |  |
**appliedAt** | [**DateTime**](DateTime.md) |  | [optional]
**createdAt** | [**DateTime**](DateTime.md) |  |
**rows** | [**BuiltList&lt;BuiltMap&lt;String, JsonObject?&gt;&gt;**](BuiltMap.md) |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
