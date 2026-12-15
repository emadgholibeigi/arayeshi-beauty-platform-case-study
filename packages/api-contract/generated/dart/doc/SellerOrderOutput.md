# arayeshi_api.model.SellerOrderOutput

## Load the model package
```dart
import 'package:arayeshi_api/api.dart';
```

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **String** |  |
**publicNumber** | **String** |  |
**seller** | [**SellerSummary**](SellerSummary.md) |  |
**status** | **String** |  |
**totals** | [**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md) |  |
**shipping** | [**BuiltMap&lt;String, JsonObject?&gt;**](JsonObject.md) |  |
**dispatchDueAt** | [**DateTime**](DateTime.md) |  |
**lines** | [**BuiltList&lt;OrderLineOutput&gt;**](OrderLineOutput.md) |  |
**timeline** | [**BuiltList&lt;TimelineOutput&gt;**](TimelineOutput.md) |  |

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
