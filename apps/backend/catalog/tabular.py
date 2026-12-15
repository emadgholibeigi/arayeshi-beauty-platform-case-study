from __future__ import annotations

import csv
import json
import zipfile
from pathlib import Path
from typing import Any

from defusedxml import ElementTree

MAX_IMPORT_BYTES = 20 * 1024 * 1024
MAX_UNCOMPRESSED_BYTES = 100 * 1024 * 1024
XLSX_NAMESPACE = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


class TabularImportError(ValueError):
    pass


def read_tabular(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        raise TabularImportError("Import file does not exist")
    if path.stat().st_size > MAX_IMPORT_BYTES:
        raise TabularImportError("Compressed import exceeds 20 MiB")
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return list(csv.DictReader(path.read_text(encoding="utf-8-sig").splitlines()))
    if suffix == ".json":
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, list) or not all(isinstance(item, dict) for item in value):
            raise TabularImportError("JSON import must be an array of objects")
        return value
    if suffix == ".xlsx":
        return read_xlsx(path)
    raise TabularImportError("Only CSV, JSON and macro-free XLSX are accepted")


def _cell_column(reference: str) -> int:
    letters = "".join(char for char in reference if char.isalpha()).upper()
    result = 0
    for char in letters:
        result = result * 26 + ord(char) - ord("A") + 1
    return result - 1


def read_xlsx(path: Path) -> list[dict[str, Any]]:
    if path.suffix.lower() != ".xlsx":
        raise TabularImportError("Macro-enabled spreadsheets are not accepted")
    with zipfile.ZipFile(path) as archive:
        total = sum(item.file_size for item in archive.infolist())
        if total > MAX_UNCOMPRESSED_BYTES:
            raise TabularImportError("Uncompressed workbook exceeds 100 MiB")
        unsafe = [
            item.filename
            for item in archive.infolist()
            if item.filename.startswith("/") or ".." in Path(item.filename).parts
        ]
        if unsafe:
            raise TabularImportError("Workbook contains unsafe archive paths")
        if any(
            name.lower().endswith(("vbaproject.bin", ".exe", ".dll")) for name in archive.namelist()
        ):
            raise TabularImportError("Executable or macro content is not accepted")
        shared: list[str] = []
        if "xl/sharedStrings.xml" in archive.namelist():
            root = ElementTree.fromstring(archive.read("xl/sharedStrings.xml"))
            shared = ["".join(node.itertext()) for node in root.findall("m:si", XLSX_NAMESPACE)]
        sheet_name = "xl/worksheets/sheet1.xml"
        if sheet_name not in archive.namelist():
            raise TabularImportError("Workbook must contain a first worksheet")
        root = ElementTree.fromstring(archive.read(sheet_name))
        rows: list[list[str]] = []
        for row in root.findall(".//m:sheetData/m:row", XLSX_NAMESPACE):
            values: list[str] = []
            for cell in row.findall("m:c", XLSX_NAMESPACE):
                index = _cell_column(cell.attrib.get("r", "A1"))
                while len(values) <= index:
                    values.append("")
                value_node = cell.find("m:v", XLSX_NAMESPACE)
                inline_node = cell.find("m:is", XLSX_NAMESPACE)
                value = value_node.text if value_node is not None and value_node.text else ""
                if cell.attrib.get("t") == "s" and value:
                    value = shared[int(value)]
                elif inline_node is not None:
                    value = "".join(inline_node.itertext())
                values[index] = value
            rows.append(values)
    if not rows:
        return []
    headers = [value.strip() for value in rows[0]]
    if not all(headers) or len(set(headers)) != len(headers):
        raise TabularImportError("Headers must be non-empty and unique")
    return [
        {
            header: values[index] if index < len(values) else ""
            for index, header in enumerate(headers)
        }
        for values in rows[1:]
        if any(value.strip() for value in values)
    ]
