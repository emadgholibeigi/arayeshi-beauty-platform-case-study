# Arayeshi Mobile App

Flutter companion client for the Arayeshi beauty and personal-care platform.

## Requirements

- Flutter 3.44.7 or a compatible stable release
- A running local API for end-to-end use

## Setup

From this directory:

```bash
flutter pub get
flutter analyze
flutter test
flutter run --dart-define=API_BASE_URL=http://127.0.0.1:8000/api/v1
```

The API URL defaults to `http://127.0.0.1:8000/api/v1`. Android emulators and physical devices may need a host address reachable from the device.
