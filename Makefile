.PHONY: backend-check web-check flutter-check compose-check infra-up infra-down

backend-check:
	.venv/bin/python -m pip check
	.venv/bin/python -m ruff check apps/backend
	.venv/bin/python -m pytest apps/backend/core/tests.py apps/backend/commerce/test_providers.py

web-check:
	npm run lint
	npm run typecheck
	npm run build

flutter-check:
	cd apps/flutter_app && flutter analyze && flutter test

compose-check:
	docker compose --env-file .env.example config -q

infra-up:
	docker compose up -d postgres redis rabbitmq opensearch minio minio-init

infra-down:
	docker compose down
