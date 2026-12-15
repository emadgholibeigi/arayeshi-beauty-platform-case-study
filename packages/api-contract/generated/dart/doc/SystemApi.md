# arayeshi_api.api.SystemApi

## Load the API package
```dart
import 'package:arayeshi_api/api.dart';
```

All URIs are relative to *http://localhost:8000/api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**healthLive**](SystemApi.md#healthlive) | **GET** /health/live/ | Process liveness
[**healthReady**](SystemApi.md#healthready) | **GET** /health/ready/ | Dependency readiness


# **healthLive**
> LiveHealth healthLive()

Process liveness

### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getSystemApi();

try {
    final response = api.healthLive();
    print(response);
} on DioException catch (e) {
    print('Exception when calling SystemApi->healthLive: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**LiveHealth**](LiveHealth.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **healthReady**
> ReadyHealth healthReady()

Dependency readiness

### Example
```dart
import 'package:arayeshi_api/api.dart';

final api = ArayeshiApi().getSystemApi();

try {
    final response = api.healthReady();
    print(response);
} on DioException catch (e) {
    print('Exception when calling SystemApi->healthReady: $e\n');
}
```

### Parameters
This endpoint does not need any parameter.

### Return type

[**ReadyHealth**](ReadyHealth.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
