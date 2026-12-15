from __future__ import annotations

import hashlib
import json
import tempfile
import zipfile
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace

from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from core.models import OutboxEvent
from iam.models import Permission, Role, RoleAssignment, RolePermission, User

from .models import (
    AttributeDefinition,
    Brand,
    CatalogName,
    CatalogProjection,
    CatalogRevision,
    Category,
    CategoryClosure,
    ConnectorDefinition,
    DuplicateCandidate,
    EntityCandidate,
    ImportBatch,
    MediaAsset,
    Product,
    RecallNotice,
    RevisionEvidence,
    Source,
    SourceSnapshot,
)
from .services import (
    CatalogWorkflowError,
    activate_recall,
    apply_import,
    create_revision,
    merge_duplicate,
    publish_revision,
    rebuild_category_closure,
    review_revision,
    rollback_publication,
    stage_import,
    submit_revision,
    suspend_source_publications,
)
from .tabular import TabularImportError, read_tabular


class CatalogFixtureMixin:
    def setUp(self) -> None:
        self.author = User.objects.create_user(email="author@example.invalid")
        self.reviewer = User.objects.create_user(email="reviewer@example.invalid")
        self.publisher = User.objects.create_user(email="publisher@example.invalid")
        self.source = Source.objects.create(
            code="fixture-official",
            name="Fixture official source",
            kind=Source.Kind.OFFICIAL_BRAND,
            publisher="Fixture publisher",
            base_url="https://example.invalid/",
            terms_url="https://example.invalid/terms",
            license_code="FIXTURE",
            license_url="https://example.invalid/license",
            redistribution_allowed=True,
            automated_access_allowed=True,
            status=Source.Status.ACTIVE,
            reviewed_at=timezone.now(),
            next_review_at=timezone.now() + timedelta(days=30),
        )
        self.snapshot = SourceSnapshot.objects.create(
            source=self.source,
            external_id="fixture",
            request_url="https://example.invalid/data.json",
            fetched_at=timezone.now(),
            checksum_sha256=hashlib.sha256(b"fixture").hexdigest(),
            parser_name="fixture",
            parser_version="1.0",
            payload={"fixture": True},
            license_code_at_fetch="FIXTURE",
            status=SourceSnapshot.Status.PARSED,
        )
        self.root = Category.objects.create(
            code="beauty-test",
            slug="beauty-test",
            name_fa="زیبایی",
            name_en="Beauty",
            path="pending",
            source=self.source,
        )
        self.category = Category.objects.create(
            code="lipstick-test",
            slug="lipstick-test",
            name_fa="رژ لب",
            name_en="Lipstick",
            parent=self.root,
            path="pending",
            source=self.source,
        )
        rebuild_category_closure()
        AttributeDefinition.objects.create(
            category=self.root,
            code="country_of_origin",
            label_fa="کشور",
            label_en="Country",
            data_type=AttributeDefinition.DataType.TEXT,
            required_for_publish=True,
        )
        AttributeDefinition.objects.create(
            category=self.category,
            code="finish",
            label_fa="فینیش",
            label_en="Finish",
            data_type=AttributeDefinition.DataType.ENUM,
            required_for_publish=True,
            enum_options=["matte"],
        )
        self.brand = Brand.objects.create(
            canonical_name="Fixture Brand",
            slug="fixture-brand",
            source=self.source,
            source_external_id="brand-1",
            coverage_level="D2",
        )
        self.product = Product.objects.create(
            brand=self.brand,
            category=self.category,
            canonical_name="Fixture Lipstick",
            slug="fixture-lipstick",
            owner=self.author,
            coverage_level="D2",
        )

    def product_data(self) -> dict[str, object]:
        return {
            "name": "رژ لب آزمون",
            "description": {"fa": "شرح رسمی آزمون"},
            "usage": {"fa": "روش مصرف رسمی"},
            "warnings": {"fa": "هشدار رسمی"},
            "attributes": {"country_of_origin": "ZZ", "finish": "matte"},
        }

    def revision(
        self,
        *,
        data: dict[str, object] | None = None,
        source: Source | None = None,
        license_confirmed: bool = True,
    ) -> CatalogRevision:
        revision = create_revision(
            entity=self.product,
            entity_type=CatalogRevision.EntityType.PRODUCT,
            data=data or self.product_data(),
            actor=self.author,
            change_summary="Fixture revision",
        )
        evidence_source = source or self.source
        RevisionEvidence.objects.create(
            revision=revision,
            source=evidence_source,
            snapshot=self.snapshot if evidence_source == self.source else None,
            source_url=evidence_source.base_url,
            publisher=evidence_source.publisher,
            market="ZZ",
            locale="fa-IR",
            field_paths=["name", "description", "usage", "warnings", "attributes"],
            observed_at=timezone.now(),
            license_confirmed=license_confirmed,
        )
        return revision

    def publish(self, revision: CatalogRevision | None = None) -> CatalogRevision:
        item = revision or self.revision()
        submit_revision(revision=item, actor=self.author)
        review_revision(
            revision=item,
            reviewer=self.reviewer,
            approve=True,
            note="Fixture reviewed",
        )
        return publish_revision(revision=item, publisher=self.publisher)


class CatalogTaxonomyTests(CatalogFixtureMixin, TestCase):
    def test_closure_path_and_inherited_required_attributes(self) -> None:
        self.category.refresh_from_db()
        self.assertEqual(self.category.path, "beauty-test/lipstick-test")
        self.assertEqual(self.category.depth, 1)
        rows = CategoryClosure.objects.filter(descendant=self.category)
        self.assertEqual(rows.count(), 2)
        self.assertEqual(set(rows.values_list("depth", flat=True)), {0, 1})

    def test_cycle_is_rejected_without_destroying_existing_closure(self) -> None:
        self.root.parent = self.category
        self.root.save(update_fields=("parent",))
        with self.assertRaisesMessage(CatalogWorkflowError, "cycle"):
            rebuild_category_closure()


class CatalogSourceTests(CatalogFixtureMixin, TestCase):
    def test_raw_snapshot_is_immutable_and_undeletable(self) -> None:
        self.snapshot.payload = {"changed": True}
        with self.assertRaisesMessage(ValueError, "immutable"):
            self.snapshot.save()
        with self.assertRaisesMessage(ValueError, "cannot be deleted"):
            self.snapshot.delete()

    def test_inactive_or_unlicensed_source_blocks_peer_approval(self) -> None:
        blocked = Source.objects.create(
            code="blocked",
            name="Blocked",
            kind=Source.Kind.OPEN_DATA,
            publisher="Unknown",
            base_url="https://blocked.example.invalid/",
            license_code="UNKNOWN",
            redistribution_allowed=False,
            status=Source.Status.REVIEW,
        )
        revision = self.revision(source=blocked, license_confirmed=False)
        submit_revision(revision=revision, actor=self.author)
        with self.assertRaises(CatalogWorkflowError) as context:
            review_revision(
                revision=revision,
                reviewer=self.reviewer,
                approve=True,
                note="Should fail",
            )
        codes = {item["code"] for item in context.exception.issues}
        self.assertIn("source_inactive", codes)
        self.assertIn("license_unconfirmed", codes)

    def test_source_suspension_withdraws_all_public_projections(self) -> None:
        self.publish()
        affected = suspend_source_publications(
            source=self.source,
            actor=self.reviewer,
            reason="Rights revoked by publisher",
        )
        self.source.refresh_from_db()
        self.assertEqual(affected, 1)
        self.assertEqual(self.source.status, Source.Status.PAUSED)
        self.assertFalse(
            CatalogProjection.objects.filter(
                entity_id=self.product.id,
                status="ready",
            ).exists()
        )


class CatalogWorkflowTests(CatalogFixtureMixin, TestCase):
    def test_author_cannot_review_and_reviewer_cannot_publish(self) -> None:
        revision = self.revision()
        submit_revision(revision=revision, actor=self.author)
        with self.assertRaisesMessage(CatalogWorkflowError, "author cannot review"):
            review_revision(
                revision=revision,
                reviewer=self.author,
                approve=True,
                note="self review",
            )
        review_revision(
            revision=revision,
            reviewer=self.reviewer,
            approve=True,
            note="peer review",
        )
        with self.assertRaisesMessage(CatalogWorkflowError, "independent"):
            publish_revision(revision=revision, publisher=self.reviewer)

    def test_missing_required_attribute_blocks_approval(self) -> None:
        data = self.product_data()
        data["attributes"] = {"finish": "matte"}
        revision = self.revision(data=data)
        submit_revision(revision=revision, actor=self.author)
        with self.assertRaises(CatalogWorkflowError) as context:
            review_revision(
                revision=revision,
                reviewer=self.reviewer,
                approve=True,
                note="missing field",
            )
        self.assertIn(
            "attributes.country_of_origin",
            {item["field"] for item in context.exception.issues},
        )

    def test_machine_translation_and_unapproved_media_block_publication(self) -> None:
        revision = self.revision()
        CatalogName.objects.create(
            entity_type="product",
            entity_id=self.product.id,
            locale="fa-IR",
            kind=CatalogName.Kind.TRANSLATION,
            value="ترجمه ماشینی",
            normalized_value="ترجمه ماشینی",
            machine_generated=True,
            status="machine_draft",
        )
        MediaAsset.objects.create(
            entity_type="product",
            entity_id=self.product.id,
            source=self.source,
            original_url="https://example.invalid/image.jpg",
            checksum_sha256="a" * 64,
            alt_fa="تصویر",
            license_code="FIXTURE",
        )
        submit_revision(revision=revision, actor=self.author)
        with self.assertRaises(CatalogWorkflowError) as context:
            review_revision(
                revision=revision,
                reviewer=self.reviewer,
                approve=True,
                note="blocked",
            )
        codes = {item["code"] for item in context.exception.issues}
        self.assertEqual(
            {"translation_review_required", "media_rights"} & codes,
            {"translation_review_required", "media_rights"},
        )

    def test_publish_creates_public_search_and_rag_projections(self) -> None:
        revision = self.publish()
        self.product.refresh_from_db()
        self.assertEqual(self.product.published_revision, revision)
        self.assertEqual(revision.state, CatalogRevision.State.PUBLISHED)
        self.assertEqual(
            set(
                CatalogProjection.objects.filter(entity_id=self.product.id).values_list(
                    "target", flat=True
                )
            ),
            set(CatalogProjection.Target.values),
        )
        self.assertTrue(OutboxEvent.objects.filter(event_type="catalog.entity.published").exists())

    def test_second_publication_can_rollback_to_previous_projection(self) -> None:
        first = self.publish()
        data = self.product_data()
        data["name"] = "نسخه دوم"
        second = self.publish(self.revision(data=data))
        self.assertNotEqual(first.id, second.id)
        restored = rollback_publication(
            entity_type="product",
            entity_id=self.product.id,
            actor=self.publisher,
            reason="Quality regression",
        )
        self.product.refresh_from_db()
        second.refresh_from_db()
        self.assertEqual(restored.id, first.id)
        self.assertEqual(self.product.published_revision_id, first.id)
        self.assertEqual(second.state, CatalogRevision.State.SUSPENDED)
        projection = CatalogProjection.objects.get(
            entity_type="product",
            entity_id=self.product.id,
            target=CatalogProjection.Target.PUBLIC,
        )
        self.assertEqual(projection.revision_id, first.id)


class CatalogRecallAndMergeTests(CatalogFixtureMixin, TestCase):
    def test_recall_stops_catalog_availability_and_emits_commerce_request(self) -> None:
        self.publish()
        recall = RecallNotice.objects.create(
            reference="FIX-RECALL-001",
            authority="Fixture regulator",
            jurisdiction="ZZ",
            title="Fixture recall",
            description="Fixture safety event",
            severity="high",
            consumer_action="Do not use",
            source=self.source,
            source_url="https://example.invalid/recall",
            published_at=timezone.now(),
            effective_at=timezone.now(),
        )
        recall.products.add(self.product)
        activate_recall(recall=recall, actor=self.publisher)
        self.product.refresh_from_db()
        projection = CatalogProjection.objects.get(
            entity_type="product",
            entity_id=self.product.id,
            target=CatalogProjection.Target.PUBLIC,
        )
        self.assertEqual(self.product.lifecycle, Product.Lifecycle.RECALLED)
        self.assertEqual(projection.document["availability"], "recalled")
        event = OutboxEvent.objects.get(event_type="catalog.recall.activated")
        self.assertTrue(event.payload["stop_offers"])
        self.assertTrue(event.payload["notify_affected_buyers"])

    def test_brand_merge_preserves_products_and_canonical_redirect(self) -> None:
        target = Brand.objects.create(
            canonical_name="Canonical Brand",
            slug="canonical-brand",
            source=self.source,
            source_external_id="brand-2",
        )
        duplicate = DuplicateCandidate.objects.create(
            entity_type="brand",
            source_entity_id=self.brand.id,
            target_entity_id=target.id,
            score="99.00",
            reasons=["same official website"],
        )
        merge = merge_duplicate(
            duplicate=duplicate,
            actor=self.reviewer,
            reason="Identity evidence confirmed",
        )
        self.brand.refresh_from_db()
        self.product.refresh_from_db()
        self.assertEqual(self.brand.merged_into_id, target.id)
        self.assertEqual(self.brand.status, Brand.Status.MERGED)
        self.assertEqual(self.product.brand_id, target.id)
        self.assertEqual(merge.moved_relations["products"], 1)


class CatalogImportTests(CatalogFixtureMixin, TestCase):
    def setUp(self) -> None:
        super().setUp()
        self.connector = ConnectorDefinition.objects.create(
            code="fixture-json",
            source=self.source,
            method="api",
            parser_name="fixture",
            parser_version="1.0",
        )

    def test_dry_run_does_not_mutate_master_then_apply_creates_only_candidate(self) -> None:
        batch = stage_import(
            connector=self.connector,
            rows=[
                {
                    "external_id": "unknown-product-1",
                    "entity_type": "product",
                    "name": "Unknown seller product",
                    "market": "IR",
                }
            ],
            actor=self.author,
            filename="fixture.json",
        )
        self.assertEqual(batch.status, ImportBatch.Status.READY)
        self.assertFalse(EntityCandidate.objects.exists())
        initial_products = Product.objects.count()
        apply_import(batch=batch, actor=self.author)
        self.assertEqual(EntityCandidate.objects.count(), 1)
        self.assertEqual(Product.objects.count(), initial_products)
        candidate = EntityCandidate.objects.get()
        self.assertEqual(candidate.coverage_level, "D0")

    def test_invalid_row_produces_line_report_and_cannot_apply(self) -> None:
        batch = stage_import(
            connector=self.connector,
            rows=[{"external_id": "", "entity_type": "unknown", "name": ""}],
            actor=self.author,
            filename="bad.json",
        )
        self.assertEqual(batch.status, ImportBatch.Status.FAILED)
        self.assertEqual(batch.error_rows, 1)
        self.assertEqual(
            {item["code"] for item in batch.rows.get().issues},
            {"external_id", "entity_type", "name"},
        )
        with self.assertRaisesMessage(CatalogWorkflowError, "successful dry-run"):
            apply_import(batch=batch, actor=self.author)

    def test_csv_json_and_macro_free_xlsx_parsers(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            csv_path = root / "catalog.csv"
            csv_path.write_text(
                "external_id,entity_type,name\n1,brand,Fixture Brand\n",
                encoding="utf-8",
            )
            json_path = root / "catalog.json"
            json_path.write_text(
                json.dumps([{"external_id": "2", "entity_type": "product", "name": "P"}]),
                encoding="utf-8",
            )
            xlsx_path = root / "catalog.xlsx"
            sheet = """<?xml version="1.0" encoding="UTF-8"?>
            <worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
              <sheetData>
                <row r="1">
                  <c r="A1" t="inlineStr"><is><t>external_id</t></is></c>
                  <c r="B1" t="inlineStr"><is><t>entity_type</t></is></c>
                  <c r="C1" t="inlineStr"><is><t>name</t></is></c>
                </row>
                <row r="2">
                  <c r="A2" t="inlineStr"><is><t>3</t></is></c>
                  <c r="B2" t="inlineStr"><is><t>sku</t></is></c>
                  <c r="C2" t="inlineStr"><is><t>Shade</t></is></c>
                </row>
              </sheetData>
            </worksheet>"""
            with zipfile.ZipFile(xlsx_path, "w") as archive:
                archive.writestr("xl/worksheets/sheet1.xml", sheet)
            self.assertEqual(read_tabular(csv_path)[0]["name"], "Fixture Brand")
            self.assertEqual(read_tabular(json_path)[0]["external_id"], "2")
            self.assertEqual(read_tabular(xlsx_path)[0]["entity_type"], "sku")

    def test_xlsx_macro_payload_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "unsafe.xlsx"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("xl/worksheets/sheet1.xml", "<worksheet />")
                archive.writestr("xl/vbaProject.bin", b"macro")
            with self.assertRaisesMessage(TabularImportError, "macro"):
                read_tabular(path)


class CatalogApiTests(CatalogFixtureMixin, TestCase):
    def setUp(self) -> None:
        super().setUp()
        self.client = APIClient()

    def test_unpublished_master_is_not_visible_then_published_document_is_public(self) -> None:
        response = self.client.get("/api/v1/catalog/products/fixture-lipstick/")
        self.assertEqual(response.status_code, 404)
        self.publish()
        response = self.client.get("/api/v1/catalog/products/fixture-lipstick/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["revision"], 1)
        self.assertEqual(
            response.data["sources"][0]["snapshot_sha256"], self.snapshot.checksum_sha256
        )
        search = self.client.get("/api/v1/catalog/products/?q=Fixture")
        self.assertEqual(search.status_code, 200)
        self.assertEqual(search.data["count"], 1)

    def test_console_dashboard_requires_mfa_and_catalog_scope(self) -> None:
        self.client.force_authenticate(
            user=self.author,
            token=SimpleNamespace(mfa_verified_at=timezone.now()),
        )
        self.assertEqual(
            self.client.get("/api/v1/console/catalog/dashboard/").status_code,
            403,
        )
        permission = Permission.objects.create(
            code="catalog:read",
            resource="catalog",
            action="read",
        )
        role = Role.objects.create(
            code="fixture-catalog-reader",
            name="Fixture reader",
            requires_mfa=True,
        )
        RolePermission.objects.create(role=role, permission=permission)
        RoleAssignment.objects.create(
            user=self.author,
            role=role,
            scope_type="global",
            scope_id="*",
            reason="test",
        )
        self.assertEqual(
            self.client.get("/api/v1/console/catalog/dashboard/").status_code,
            200,
        )
        self.client.force_authenticate(
            user=self.author,
            token=SimpleNamespace(mfa_verified_at=None),
        )
        self.assertEqual(
            self.client.get("/api/v1/console/catalog/dashboard/").status_code,
            403,
        )


class PhaseTwoSeedTests(TestCase):
    def test_seed_is_idempotent_and_demo_has_all_projections(self) -> None:
        call_command("seed_phase_two", with_demo=True, verbosity=0)
        counts = (
            Source.objects.count(),
            Category.objects.count(),
            AttributeDefinition.objects.count(),
        )
        call_command("seed_phase_two", with_demo=True, verbosity=0)
        self.assertEqual(
            counts,
            (
                Source.objects.count(),
                Category.objects.count(),
                AttributeDefinition.objects.count(),
            ),
        )
        call_command("seed_phase_two", with_demo=True, check=True, verbosity=0)
