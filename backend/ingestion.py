import base64
import csv
import io
import json
import os
import re
from typing import Any, Dict, List, Optional

from docx import Document
from PIL import Image
from pypdf import PdfReader

from content_safety import ContentRejected, sanitize_logo_data_uri, sniff_image_mime

SUPPORTED_TEXT_EXTS = {".md", ".txt", ".json", ".csv"}
SUPPORTED_DOC_EXTS = {".pdf", ".docx"}
SUPPORTED_IMG_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
MAX_FILE_BYTES = int(os.environ.get("WEB_STUDIO_MAX_FILE_BYTES", str(4 * 1024 * 1024)))
MAX_REQUEST_BYTES = int(os.environ.get("WEB_STUDIO_MAX_REQUEST_BYTES", str(12 * 1024 * 1024)))
INGEST_TIMEOUT_SECONDS = float(os.environ.get("WEB_STUDIO_INGEST_TIMEOUT", "8"))
_EXT_MIME = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".svg": "image/svg+xml",
}


def assert_ingest_budget(files: List[tuple], *, max_file: int = MAX_FILE_BYTES, max_total: int = MAX_REQUEST_BYTES) -> None:
    """files es una lista de (nombre, bytes ya decodificados)."""
    total = 0
    for name, raw in files:
        size = len(raw)
        if size > max_file:
            raise ValueError(f"{name}: supera el límite de {max_file} bytes")
        total += size
        if total > max_total:
            raise ValueError(f"La solicitud supera el límite agregado de {max_total} bytes")


def extract_text_from_file(filename: str, raw_bytes: bytes) -> Dict[str, Any]:
    """Extract real text or image asset metadata from PDF, DOCX, MD, TXT, JSON, CSV, or images/logos."""
    if len(raw_bytes) > MAX_FILE_BYTES:
        raise ValueError(f"{filename}: supera el límite de {MAX_FILE_BYTES} bytes")
    ext = os.path.splitext(os.path.basename(filename).lower())[1]
    if ext in SUPPORTED_IMG_EXTS:
        expected = _EXT_MIME[ext]
        try:
            sniffed = sniff_image_mime(raw_bytes)
        except ContentRejected as exc:
            raise ValueError(f"{filename}: {exc}") from exc
        if sniffed != expected:
            raise ValueError(f"{filename}: el contenido no coincide con la extensión {ext}")
        declared = f"data:{sniffed};base64,{base64.b64encode(raw_bytes).decode('ascii')}"
        try:
            safe_uri = sanitize_logo_data_uri(declared)
        except ContentRejected as exc:
            raise ValueError(f"{filename}: {exc}") from exc
        width, height = None, None
        if sniffed != "image/svg+xml":
            with Image.open(io.BytesIO(raw_bytes)) as im:
                width, height = im.size
        return {
            "kind": "image",
            "filename": os.path.basename(filename),
            "format": ext.lstrip(".").upper(),
            "bytes": len(raw_bytes),
            "width": width,
            "height": height,
            "data_uri": safe_uri,
            "text": "",
        }

    text = ""
    pages = 1
    if ext == ".pdf":
        reader = PdfReader(io.BytesIO(raw_bytes))
        pages = len(reader.pages)
        if pages > 40:
            raise ValueError(f"{filename}: el PDF supera las 40 páginas permitidas")
        parts = []
        for p in reader.pages:
            t = p.extract_text() or ""
            if t.strip():
                parts.append(t.strip())
        text = "\n\n".join(parts)
    elif ext == ".docx":
        doc = Document(io.BytesIO(raw_bytes))
        parts = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
        for tbl in doc.tables:
            for row in tbl.rows:
                row_txt = " | ".join(c.text.strip() for c in row.cells if c.text.strip())
                if row_txt:
                    parts.append(row_txt)
        text = "\n".join(parts)
    elif ext == ".json":
        decoded = raw_bytes.decode("utf-8", errors="ignore")
        try:
            obj = json.loads(decoded)
            text = json.dumps(obj, ensure_ascii=False, indent=2)
        except Exception:
            text = decoded
    elif ext == ".csv":
        decoded = raw_bytes.decode("utf-8", errors="ignore")
        rows = list(csv.reader(io.StringIO(decoded)))
        text = "\n".join(" | ".join(r) for r in rows[:80])
    elif ext in SUPPORTED_TEXT_EXTS:
        text = raw_bytes.decode("utf-8", errors="ignore")
    else:
        raise ValueError(f"Formato no soportado: {ext}")

    return {
        "kind": "document",
        "filename": filename,
        "format": ext.lstrip(".").upper(),
        "bytes": len(raw_bytes),
        "pages": pages,
        "text": text.strip(),
    }


def _find_section_lines(text: str, keywords: List[str], max_items: int = 6) -> List[str]:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    found: List[str] = []
    capture = False
    for ln in lines:
        low = ln.lower()
        is_heading = ln.startswith("#") or ln.endswith(":") or (len(ln) < 60 and any(k in low for k in keywords))
        if any(k in low for k in keywords) and len(ln) < 85:
            # Check inline value after colon
            if ":" in ln:
                after = ln.split(":", 1)[1].strip(" -*•\t")
                if len(after) > 3:
                    found.append(after)
            capture = True
            continue
        if capture:
            if ln.startswith("#") or (ln.endswith(":") and not ln.startswith(("-", "*", "•"))):
                capture = False
                continue
            cleaned = ln.lstrip("-*•0123456789.) \t").strip()
            if len(cleaned) >= 4:
                found.append(cleaned[:180])
            if len(found) >= max_items:
                break
    return list(dict.fromkeys(found))[:max_items]


def structure_corporate_content(extracted_items: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Structure corporate content into 9 canonical sections WITHOUT inventing missing data.
    Explicitly flags every missing field in `missing_fields`.
    """
    docs = [x for x in extracted_items if x["kind"] == "document"]
    assets = [
        {
            "filename": x["filename"],
            "format": x["format"],
            "bytes": x["bytes"],
            "width": x["width"],
            "height": x["height"],
            "data_uri": x["data_uri"],
        }
        for x in extracted_items
        if x["kind"] == "image"
    ]

    full_text = "\n\n".join(d["text"] for d in docs if d.get("text"))
    lines = [ln.strip(" #*•-\t") for ln in full_text.splitlines() if ln.strip()]

    # 1. Brand identity
    company_name = None
    m_brand = re.search(r"(?:empresa|marca|compa[ñn][íi]a|company|brand|nombre)\s*:\s*(.+)", full_text, re.I)
    if m_brand:
        company_name = m_brand.group(1).strip()[:80]
    elif lines:
        first = lines[0]
        if 2 <= len(first) <= 70:
            company_name = first.split("—")[0].split("-")[0].strip()

    m_tag = re.search(r"(?:tagline|eslogan|lema|propuesta de valor|titular)\s*:\s*(.+)", full_text, re.I)
    tagline = m_tag.group(1).strip()[:140] if m_tag else None
    hex_colors = list(dict.fromkeys(c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", full_text)))[:6]

    # 2. Sector
    m_sector = re.search(r"(?:sector|industria|industry|rubro)\s*:\s*(.+)", full_text, re.I)
    sector = m_sector.group(1).strip()[:80] if m_sector else None

    # 3-6. Services, Products, Target Audience, Commercial Goals
    services = _find_section_lines(full_text, ["servicios", "services", "soluciones", "solutions"])
    products = _find_section_lines(full_text, ["productos", "products", "catálogo", "catalogo", "planes"])
    target_audience = _find_section_lines(full_text, ["público objetivo", "publico objetivo", "target audience", "clientes objetivo", "audiencia"], max_items=3)
    commercial_goals = _find_section_lines(full_text, ["objetivos comerciales", "objetivos", "goals", "metas"], max_items=4)

    # 7. Contact info (strict regex — never invented!)
    emails = list(dict.fromkeys(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", full_text)))[:3]
    phones = list(dict.fromkeys(re.findall(r"(?:\+\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?)?\d{3,4}[\s.-]?\d{4}", full_text)))[:3]
    urls = list(dict.fromkeys(re.findall(r"https?://[^\s)\]>]+", full_text)))[:3]
    m_loc = re.search(r"(?:ubicaci[óo]n|ciudad|sede|location|presencia)\s*:\s*(.+)", full_text, re.I)
    location = m_loc.group(1).strip()[:100] if m_loc else None

    # 8. Functional requirements
    functional_reqs = _find_section_lines(
        full_text,
        ["requisitos funcionales", "funcionalidades", "features", "requerimientos", "módulos", "modulos"],
        max_items=6,
    )

    # 9. Page content highlights
    page_content = [ln[:200] for ln in lines if 25 <= len(ln) <= 220][:8]

    # Missing fields detection (honest, zero invention)
    missing_fields: List[str] = []
    if not company_name:
        missing_fields.append("Identidad de marca: Nombre oficial de la empresa")
    if not tagline:
        missing_fields.append("Identidad de marca: Eslogan / Tagline comercial")
    if not hex_colors:
        missing_fields.append("Identidad de marca: Paleta de colores corporativos (HEX)")
    if not sector:
        missing_fields.append("Sector / Industria principal")
    if not services:
        missing_fields.append("Listado detallado de servicios")
    if not products:
        missing_fields.append("Listado de productos o paquetes")
    if not target_audience:
        missing_fields.append("Público objetivo / Perfil de cliente ideal")
    if not commercial_goals:
        missing_fields.append("Objetivos comerciales y métricas de conversión")
    if not emails:
        missing_fields.append("Contacto: Correo electrónico corporativo")
    if not phones:
        missing_fields.append("Contacto: Teléfono o WhatsApp empresarial")
    if not functional_reqs:
        missing_fields.append("Requisitos funcionales específicos del sitio web")
    if not assets:
        missing_fields.append("Activos visuales: Logotipo o imágenes propias de marca")

    return {
        "files_processed": [
            {
                "filename": d["filename"],
                "format": d["format"],
                "bytes": d["bytes"],
                "pages": d.get("pages", 1),
                "chars_extracted": len(d.get("text", "")),
            }
            for d in docs
        ],
        "assets": assets,
        "structured": {
            "brand_identity": {
                "company_name": company_name,
                "tagline": tagline,
                "colors": hex_colors,
                "has_logo": len(assets) > 0,
            },
            "sector": sector,
            "services": services,
            "products": products,
            "target_audience": target_audience,
            "commercial_goals": commercial_goals,
            "contact_info": {
                "emails": emails,
                "phones": phones,
                "urls": urls,
                "location": location,
            },
            "functional_requirements": functional_reqs,
            "page_content": page_content,
        },
        "missing_fields": missing_fields,
        "raw_excerpt": full_text[:1500],
    }
