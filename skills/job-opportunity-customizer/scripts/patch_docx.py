#!/usr/bin/env python3
"""
patch_docx.py - OOXML-safe document inspection and patching utility.

Features:
- Inspect document paragraphs and styles without altering XML structure.
- Replace whole paragraph texts by index while preserving paragraph properties
  (<w:pPr> - margins, bullets, alignment, spacing) and run properties (<w:rPr> - font, size, weight).
- Perform exact substring replacements across text nodes.
- Dump clean plain text for review, diffing, and keyword matching.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
V_NS = "urn:schemas-microsoft.com:vml"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
W10_NS = "urn:schemas-microsoft.com:office:word"
W14_NS = "http://schemas.microsoft.com/office/word/2010/wordml"
W15_NS = "http://schemas.microsoft.com/office/word/2012/wordml"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"
XML_NS = "http://www.w3.org/XML/1998/namespace"

NAMESPACES = [
    ("w", W_NS),
    ("r", R_NS),
    ("m", M_NS),
    ("v", V_NS),
    ("wp", WP_NS),
    ("w10", W10_NS),
    ("w14", W14_NS),
    ("w15", W15_NS),
    ("a", A_NS),
    ("pic", PIC_NS),
    ("xml", XML_NS),
]

for prefix, uri in NAMESPACES:
    try:
        ET.register_namespace(prefix, uri)
    except Exception:
        pass

W = f"{{{W_NS}}}"


def read_docx_parts(docx_path: str | Path) -> dict[str, bytes]:
    with zipfile.ZipFile(docx_path, "r") as z:
        return {item.filename: z.read(item.filename) for item in z.infolist()}


def write_docx_parts(out_path: str | Path, parts: dict[str, bytes]) -> None:
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for fname, data in parts.items():
            z.writestr(fname, data)


def get_paragraph_text(p_elem: ET.Element) -> str:
    texts: list[str] = []
    for node in p_elem.iter(f"{W}t"):
        if node.text:
            texts.append(node.text)
    return "".join(texts)


def get_body_paragraphs(tree: ET.ElementTree) -> list[ET.Element]:
    body = tree.find(f"{W}body")
    if body is None:
        return []
    return body.findall(f"{W}p")


def inspect_document(docx_path: str | Path, part_name: str = "word/document.xml") -> None:
    parts = read_docx_parts(docx_path)
    if part_name not in parts:
        print(f"Error: {part_name} not found in {docx_path}", file=sys.stderr)
        return

    tree = ET.fromstring(parts[part_name])
    body = tree.find(f"{W}body")
    if body is None:
        paragraphs = tree.findall(f"{W}p")
    else:
        paragraphs = body.findall(f"{W}p")

    print(f"=== Document Inspection: {docx_path} ({part_name}) ===")
    print(f"Total Paragraphs: {len(paragraphs)}\n")

    for idx, p in enumerate(paragraphs):
        pPr = p.find(f"{W}pPr")
        style = "Normal"
        is_bullet = False
        if pPr is not None:
            pStyle = pPr.find(f"{W}pStyle")
            if pStyle is not None:
                style = pStyle.attrib.get(f"{W}val", "Normal")
            numPr = pPr.find(f"{W}numPr")
            if numPr is not None:
                is_bullet = True

        runs = p.findall(f"{W}r")
        text = get_paragraph_text(p).strip()
        bullet_flag = " [BULLET]" if is_bullet else ""
        preview = (text[:90] + "...") if len(text) > 90 else text
        if not preview:
            preview = "<empty / spacing>"
        print(f"P{idx:02d} [{style}]{bullet_flag} (runs: {len(runs)}): {preview}")


def dump_plain_text(docx_path: str | Path) -> str:
    parts = read_docx_parts(docx_path)
    lines: list[str] = []
    if "word/document.xml" in parts:
        tree = ET.fromstring(parts["word/document.xml"])
        for p in tree.iter(f"{W}p"):
            t = get_paragraph_text(p).strip()
            if t:
                lines.append(t)
    return "\n\n".join(lines)


def set_paragraphs(
    docx_path: str | Path,
    out_docx_path: str | Path,
    updates: dict[int, str],
    part_name: str = "word/document.xml",
) -> None:
    parts = read_docx_parts(docx_path)
    if part_name not in parts:
        raise FileNotFoundError(f"{part_name} not in {docx_path}")

    tree = ET.fromstring(parts[part_name])
    body = tree.find(f"{W}body")
    paragraphs = body.findall(f"{W}p") if body is not None else tree.findall(f"{W}p")

    for idx_str, new_text in updates.items():
        idx = int(idx_str)
        if idx < 0 or idx >= len(paragraphs):
            raise IndexError(f"Paragraph index {idx} out of range (0..{len(paragraphs)-1})")

        p = paragraphs[idx]

        # Extract first existing run's rPr to preserve font, size, weight, etc.
        first_rPr: ET.Element | None = None
        for r in p.findall(f"{W}r"):
            rPr = r.find(f"{W}rPr")
            if rPr is not None:
                first_rPr = ET.fromstring(ET.tostring(rPr))
                break

        # If no rPr found, check pPr default rPr
        if first_rPr is None:
            pPr = p.find(f"{W}pPr")
            if pPr is not None and pPr.find(f"{W}rPr") is not None:
                first_rPr = ET.fromstring(ET.tostring(pPr.find(f"{W}rPr")))

        # Remove existing runs and hyperlink text elements
        for child in list(p):
            if child.tag in (f"{W}r", f"{W}hyperlink"):
                p.remove(child)

        # Create new run with preserved properties
        new_r = ET.SubElement(p, f"{W}r")
        if first_rPr is not None:
            new_r.append(first_rPr)

        new_t = ET.SubElement(new_r, f"{W}t")
        new_t.set(f"{{{XML_NS}}}space", "preserve")
        new_t.text = str(new_text)

    parts[part_name] = ET.tostring(tree, encoding="utf-8", xml_declaration=True)
    write_docx_parts(out_docx_path, parts)


def replace_text_substrings(
    docx_path: str | Path,
    out_docx_path: str | Path,
    replacements: dict[str, str],
    target_parts: list[str] | None = None,
) -> None:
    parts = read_docx_parts(docx_path)
    if target_parts is None:
        target_parts = [k for k in parts.keys() if k.startswith("word/") and k.endswith(".xml")]

    for part_name in target_parts:
        if part_name not in parts:
            continue
        try:
            tree = ET.fromstring(parts[part_name])
        except Exception:
            continue

        changed = False

        # First try direct substitution on individual <w:t> elements
        for t_node in tree.iter(f"{W}t"):
            if t_node.text:
                for old_val, new_val in replacements.items():
                    if old_val in t_node.text:
                        t_node.text = t_node.text.replace(old_val, new_val)
                        t_node.set(f"{{{XML_NS}}}space", "preserve")
                        changed = True

        # Second pass: check across paragraphs where text might span across multiple runs
        for p in tree.iter(f"{W}p"):
            p_text = get_paragraph_text(p)
            for old_val, new_val in replacements.items():
                if old_val in p_text and not any(old_val in (t.text or "") for t in p.iter(f"{W}t")):
                    # Text spans across multiple runs in this paragraph.
                    # Consolidate into single run while keeping first run's rPr.
                    first_rPr = None
                    for r in p.findall(f"{W}r"):
                        if r.find(f"{W}rPr") is not None:
                            first_rPr = ET.fromstring(ET.tostring(r.find(f"{W}rPr")))
                            break

                    new_paragraph_text = p_text.replace(old_val, new_val)
                    for child in list(p):
                        if child.tag in (f"{W}r", f"{W}hyperlink"):
                            p.remove(child)

                    new_r = ET.SubElement(p, f"{W}r")
                    if first_rPr is not None:
                        new_r.append(first_rPr)
                    new_t = ET.SubElement(new_r, f"{W}t")
                    new_t.set(f"{{{XML_NS}}}space", "preserve")
                    new_t.text = new_paragraph_text
                    changed = True
                    p_text = new_paragraph_text

        if changed:
            parts[part_name] = ET.tostring(tree, encoding="utf-8", xml_declaration=True)

    write_docx_parts(out_docx_path, parts)


def main() -> None:
    parser = argparse.ArgumentParser(description="OOXML-safe DOCX patcher and inspector.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # inspect
    p_insp = subparsers.add_parser("inspect", help="Inspect paragraphs and styles")
    p_insp.add_argument("docx", help="Path to DOCX file")
    p_insp.add_argument("--part", default="word/document.xml", help="XML part name to inspect")

    # dump
    p_dump = subparsers.add_parser("dump-text", help="Dump plain text of document")
    p_dump.add_argument("docx", help="Path to DOCX file")

    # set-paragraphs
    p_set = subparsers.add_parser("set-paragraphs", help="Update whole paragraphs by index")
    p_set.add_argument("input_docx", help="Path to input DOCX")
    p_set.add_argument("output_docx", help="Path to output DOCX")
    p_set.add_argument(
        "--json",
        dest="json_data",
        required=True,
        help="JSON string or path to JSON file containing {index: new_text}",
    )
    p_set.add_argument("--part", default="word/document.xml", help="XML part name")

    # replace-text
    p_rep = subparsers.add_parser("replace-text", help="Replace substrings across text nodes")
    p_rep.add_argument("input_docx", help="Path to input DOCX")
    p_rep.add_argument("output_docx", help="Path to output DOCX")
    p_rep.add_argument(
        "--json",
        dest="json_data",
        required=True,
        help="JSON string or path to JSON file containing {old_text: new_text}",
    )

    args = parser.parse_args()

    if args.command == "inspect":
        inspect_document(args.docx, args.part)
    elif args.command == "dump-text":
        print(dump_plain_text(args.docx))
    elif args.command == "set-paragraphs":
        if os.path.exists(args.json_data):
            with open(args.json_data, "r", encoding="utf-8") as f:
                updates = json.load(f)
        else:
            updates = json.loads(args.json_data)
        set_paragraphs(args.input_docx, args.output_docx, updates, args.part)
        print(f"Updated {len(updates)} paragraph(s) -> {args.output_docx}")
    elif args.command == "replace-text":
        if os.path.exists(args.json_data):
            with open(args.json_data, "r", encoding="utf-8") as f:
                replacements = json.load(f)
        else:
            replacements = json.loads(args.json_data)
        replace_text_substrings(args.input_docx, args.output_docx, replacements)
        print(f"Applied {len(replacements)} replacement rule(s) -> {args.output_docx}")


if __name__ == "__main__":
    main()
