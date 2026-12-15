# arayeshi_api.model.SearchResult

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**query** | **String** |  |
**normalizedQuery** | **String** |  |
**correctedQuery** | **String** |  |
**count** | **int** |  |
**limit** | **int** |  |
**offset** | **int** |  |
**results** | [**BuiltList&lt;BuiltMap&lt;String, JsonObject?&gt;&gt;**](BuiltMap.md) |  |
**facets** | [**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md) |  |
**backend** | **String** |  |
**degraded** | **bool** |  |
**tookMs** | **int** |  |
**capabilities** | **BuiltMap&lt;String, bool&gt;** |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
