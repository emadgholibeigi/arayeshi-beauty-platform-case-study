# arayeshi_api.model.QuerySuggestion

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
**locale** | **String** |  | [optional] [default to 'fa-IR']
**text** | **String** |  |
**normalizedText** | **String** |  |
**kind** | [**QuerySuggestionKindEnum**](QuerySuggestionKindEnum.md) |  | [optional] [default to QuerySuggestionKindEnum.query]
**destination** | **String** |  | [optional]
**weight** | **int** |  | [optional]
**active** | **bool** |  | [optional]
**sponsored** | **bool** |  | [optional]
**sourceLabel** | **String** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
