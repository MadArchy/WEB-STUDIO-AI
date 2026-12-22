"""Static portal on 8095 with byte-range support so scroll-scrubbed videos can seek."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pathsafe import PathRejected
from portal_config import clear as clear_api_config
from portal_config import detect_provider
from portal_config import save as save_api_config
from portal_config import status as api_config_status
from session_pages import create_page, list_pages
from vitrina_picker import propose_pages

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "generated_projects")
MAX_BODY = 2_000_000
MAX_CONFIG_BODY = 4_096


class RangeHandler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".woff2": "font/woff2",
        ".woff": "font/woff",
        ".mp4": "video/mp4",
        ".webp": "image/webp",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def send_head(self):
        path = self.translate_path(self.path)
        if os.path.isdir(path) or not os.path.isfile(path) or "Range" not in self.headers:
            return super().send_head()
        size = os.path.getsize(path)
        header = self.headers.get("Range", "")
        if not header.startswith("bytes=") or "," in header:
            return super().send_head()
        spec = header[6:].strip()
        start_s, _, end_s = spec.partition("-")
        try:
            if start_s == "":
                length = int(end_s)
                start = max(0, size - length)
                end = size - 1
            else:
                start = int(start_s)
                end = int(end_s) if end_s else size - 1
        except ValueError:
            self.send_error(400, "Bad range")
            return None
        if start >= size or start < 0 or end < start:
            self.send_response(416)
            self.send_header("Content-Range", f"bytes */{size}")
            self.end_headers()
            return None
        end = min(end, size - 1)
        ctype = self.guess_type(path)
        self.send_response(206)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(end - start + 1))
        self.end_headers()
        handle = open(path, "rb")
        handle.seek(start)
        self._range_left = end - start + 1
        return handle

    def copyfile(self, source, outputfile):
        left = getattr(self, "_range_left", None)
        if left is None:
            return super().copyfile(source, outputfile)
        while left > 0:
            chunk = source.read(min(64 * 1024, left))
            if not chunk:
                break
            outputfile.write(chunk)
            left -= len(chunk)
        self._range_left = None

    def end_headers(self):
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def _json(self, status, payload):
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def _read_json_body(self, max_bytes: int) -> dict:
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            raise ValueError("La solicitud no es válida.")
        if length <= 0 or length > max_bytes:
            raise ValueError("La solicitud es demasiado grande.")
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise ValueError("Envía la configuración en JSON.")
        if not isinstance(payload, dict):
            raise ValueError("La solicitud no es válida.")
        return payload

    def do_GET(self):
        path = unquote(self.path.split("?", 1)[0])
        if path == "/api/sesion":
            self._json(200, list_pages())
            return
        if path == "/api/config":
            self._json(200, api_config_status())
            return
        if path == "/favicon.ico":
            icono = (
                "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>"
                "<rect width='32' height='32' rx='8' fill='#111'/>"
                "<circle cx='16' cy='16' r='7' fill='#f3efe6'/></svg>"
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml")
            self.send_header("Content-Length", str(len(icono)))
            self.send_header("Cache-Control", "public, max-age=86400")
            self.end_headers()
            self.wfile.write(icono)
            return
        return super().do_GET()

    def do_POST(self):
        path = unquote(self.path.split("?", 1)[0])
        if path == "/api/config":
            try:
                payload = self._read_json_body(MAX_CONFIG_BODY)
                result = save_api_config(
                    str(payload.get("api_key") or payload.get("key") or ""),
                    str(payload.get("provider") or ""),
                    str(payload.get("provider_id") or ""),
                )
            except ValueError as exc:
                self._json(400, {"error": str(exc)})
                return
            except Exception:
                self._json(500, {"error": "No se pudo guardar la clave."})
                return
            self._json(200, result)
            return
        if path == "/api/config/clear":
            try:
                length = int(self.headers.get("Content-Length", "0") or "0")
            except ValueError:
                length = 0
            if length > 0:
                self.rfile.read(min(length, MAX_CONFIG_BODY))
            self._json(200, clear_api_config())
            return
        if path == "/api/config/detect":
            try:
                payload = self._read_json_body(MAX_CONFIG_BODY)
                key = str(payload.get("api_key") or payload.get("key") or "").strip()
                if not key:
                    raise ValueError("Pega una clave de API.")
                result = detect_provider(key)
            except ValueError as exc:
                self._json(400, {"error": str(exc)})
                return
            except Exception:
                self._json(500, {"error": "No se pudo reconocer la clave."})
                return
            self._json(200, result)
            return
        if path == "/api/proponer":
            try:
                payload = self._read_json_body(8_192)
                result = propose_pages(
                    str(payload.get("idea") or ""),
                    str(payload.get("audience") or ""),
                    str(payload.get("tone") or ""),
                    str(payload.get("lang") or "es"),
                )
            except ValueError as exc:
                self._json(400, {"ok": False, "error": str(exc), "picks": []})
                return
            except Exception:
                self._json(500, {"ok": False, "error": "No se pudieron proponer páginas.", "picks": []})
                return
            self._json(200 if result.get("ok") else 400, result)
            return
        if path == "/api/contacto":
            origen = self.headers.get("Origin")
            if origen:
                from urllib.parse import urlparse
                if urlparse(origen).hostname not in ("127.0.0.1", "localhost"):
                    self._json(403, {"ok": False, "error": "Origen no permitido."})
                    return
            try:
                payload = self._read_json_body(20_000)
                agente = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "agente-diseno")
                if agente not in sys.path:
                    sys.path.insert(0, agente)
                from agente.contacto import guardar
                resultado = guardar(payload)
            except ValueError as exc:
                self._json(400, {"ok": False, "error": str(exc)})
                return
            except Exception:
                self._json(500, {"ok": False, "error": "No se pudo guardar el mensaje."})
                return
            self._json(200 if resultado.get("ok") else 400, resultado)
            return
        if path != "/api/sesion/crear":
            self.send_error(404, "No encontrado")
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._json(400, {"error": "La solicitud no es válida."})
            return
        if length <= 0 or length > MAX_BODY:
            self._json(400, {"error": "La solicitud es demasiado grande."})
            return
        body = self.rfile.read(length)
        try:
            fields, logo_name, logo_bytes = _parse_multipart(self.headers.get("Content-Type", ""), body)
            entry = create_page(
                fields.get("template", ""),
                fields.get("brand", ""),
                fields.get("idea", ""),
                logo_name,
                logo_bytes,
            )
        except (ValueError, PathRejected) as exc:
            self._json(400, {"error": str(exc)})
            return
        except Exception:
            self._json(500, {"error": "No se pudo crear la página."})
            return
        self._json(201, entry)


def _parse_multipart(content_type: str, body: bytes):
    if "multipart/form-data" not in content_type or "boundary=" not in content_type:
        raise ValueError("Envía la marca y la idea desde el formulario.")
    boundary = content_type.split("boundary=", 1)[1].strip().strip('"').encode("utf-8")
    fields = {}
    logo_name = ""
    logo_bytes = b""
    for part in body.split(b"--" + boundary):
        if b"Content-Disposition" not in part:
            continue
        header, _, data = part.partition(b"\r\n\r\n")
        if not data:
            continue
        data = data.rsplit(b"\r\n", 1)[0]
        disposition = header.decode("utf-8", "ignore")
        name = ""
        filename = ""
        for item in disposition.split(";"):
            item = item.strip()
            if item.startswith("name="):
                name = item.split("=", 1)[1].strip('"')
            elif item.startswith("filename="):
                filename = item.split("=", 1)[1].strip('"')
        if name == "logo" and filename:
            logo_name = os.path.basename(filename)
            logo_bytes = data
        elif name:
            fields[name] = data.decode("utf-8", "ignore")
    return fields, logo_name, logo_bytes


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8095), RangeHandler).serve_forever()
