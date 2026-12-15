# Arayeshi Beauty Platform

A Persian-first beauty and personal-care product discovery platform focused on transparent product information, guided selection, and traceable marketplace offers.

This repository contains the application source for portfolio review. It is not a production deployment.

## Interface previews

### Ongoing care and support

![Care and support page preview](screenshots/continuous-care-desktop.png)

### Data provenance

![Data provenance page preview](screenshots/data-provenance-desktop.png)

These are local browser captures of the frontend. No production API, account, or live service was used, and the images contain no customer or account data.

## What is included

- `apps/backend`: Django and Django REST Framework API.
- `apps/storefront`: Next.js storefront for product discovery and care flows.
- `apps/console`: Next.js operations and administration interface.
- `apps/flutter_app`: Flutter mobile client.
- `packages`: shared API contract, generated clients, design tokens, analytics schema, and policy metadata.
- `scripts`, `infrastructure`, and `third_party`: project utilities, infrastructure examples, and the vendored Flutter dependency with its upstream license.

Internal reports and runbooks, source datasets, local databases, customer data, credentials, and deployment state are not included. The `.env.example` files contain local placeholders only. Docker service ports are bound to loopback by default; do not use the example credentials in a shared or production environment.

## Technology

Django, Django REST Framework, PostgreSQL, Redis, RabbitMQ, OpenSearch, MinIO, Next.js, React, TypeScript, and Flutter.

## Local development

### Requirements

- Python 3.12
- Node.js 24 and npm 11
- Flutter 3.44.7
- Docker Compose

### Install dependencies

From the repository root:

```bash
cp .env.example .env
python3 -m venv .venv
.venv/bin/python -m pip install -e "apps/backend[dev]"
npm ci
cd apps/flutter_app && flutter pub get
```

The `.env` file is for local development. Replace its placeholder values before use and never deploy them.

### Start local services and the API

From the repository root:

```bash
docker compose up -d postgres redis rabbitmq opensearch minio minio-init
docker compose run --rm backend python manage.py migrate
docker compose up backend
```

The API is available at `http://127.0.0.1:8000`. Keep the backend running while starting a frontend.

### Start the web apps

In separate terminals, from the repository root:

```bash
API_BASE_URL=http://127.0.0.1:8000/api/v1 NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000/api/v1 npm run dev:storefront
```

```bash
API_BASE_URL=http://127.0.0.1:8000/api/v1 NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000/api/v1 npm run dev:console
```

The storefront runs on port `3000`; the console runs on port `3001`.

### Run the mobile app

From `apps/flutter_app`:

```bash
flutter run --dart-define=API_BASE_URL=http://127.0.0.1:8000/api/v1
```

For an Android emulator or physical device, use an API host reachable from that device instead of `127.0.0.1`.

### Checks

```bash
.venv/bin/python -m pytest apps/backend/core/tests.py apps/backend/commerce/test_providers.py
npm run lint
npm run typecheck
npm run build
cd apps/flutter_app && flutter analyze && flutter test
```

The backend command above runs dataset-independent tests. The full integration suite and seed/evaluation commands require catalog and evaluation datasets, which are intentionally not part of this source release.

## Project status and reuse

The project is prepared for UAT; this repository does not claim public production operation. It is published for review, and no open-source license is granted to the project code. Third-party components remain subject to their own licenses; see the notices retained with those components.
