"""Generador glTF 2.0 binario (.glb) con materiales PBR para activos 3D propios."""

from __future__ import annotations

import json
import math
import struct
from typing import Any, Dict, List, Tuple

import numpy as np


def _pad4(data: bytes, fill: bytes = b"\x00") -> bytes:
    rem = len(data) % 4
    return data if rem == 0 else data + fill * (4 - rem)


def _compute_normals(positions: np.ndarray, indices: np.ndarray) -> np.ndarray:
    normals = np.zeros_like(positions, dtype=np.float32)
    tris = indices.reshape(-1, 3)
    v0 = positions[tris[:, 0]]
    v1 = positions[tris[:, 1]]
    v2 = positions[tris[:, 2]]
    face_n = np.cross(v1 - v0, v2 - v0)
    for k in range(3):
        np.add.at(normals, tris[:, k], face_n)
    lens = np.linalg.norm(normals, axis=1, keepdims=True)
    lens = np.where(lens < 1e-6, 1.0, lens)
    return (normals / lens).astype(np.float32)


def _extrude_polygon(
    points_2d: List[Tuple[float, float]],
    depth: float,
    offset: Tuple[float, float, float] = (0.0, 0.0, 0.0),
    tilt_xy: Tuple[float, float] = (0.0, 0.0),
) -> Tuple[np.ndarray, np.ndarray]:
    """Extruye un polígono 2D con tapa frontal, trasera y paredes laterales."""
    n = len(points_2d)
    hz = depth * 0.5
    cx = sum(p[0] for p in points_2d) / n
    cy = sum(p[1] for p in points_2d) / n

    verts: List[List[float]] = []
    # 0..n-1 front ring, n..2n-1 back ring, 2n front center, 2n+1 back center
    for x, y in points_2d:
        verts.append([x, y, hz])
    for x, y in points_2d:
        verts.append([x, y, -hz])
    verts.append([cx, cy, hz])
    verts.append([cx, cy, -hz])

    pos = np.array(verts, dtype=np.float32)
    rx, ry = tilt_xy
    if rx or ry:
        cxr, sxr = math.cos(rx), math.sin(rx)
        cyr, syr = math.cos(ry), math.sin(ry)
        rot_x = np.array([[1, 0, 0], [0, cxr, -sxr], [0, sxr, cxr]], dtype=np.float32)
        rot_y = np.array([[cyr, 0, syr], [0, 1, 0], [-syr, 0, cyr]], dtype=np.float32)
        pos = pos @ rot_x.T @ rot_y.T
    pos += np.array(offset, dtype=np.float32)

    idx: List[int] = []
    fc = 2 * n
    bc = 2 * n + 1
    for i in range(n):
        j = (i + 1) % n
        idx.extend([fc, i, j])
        idx.extend([bc, n + j, n + i])
        idx.extend([i, n + i, n + j])
        idx.extend([i, n + j, j])
    return pos, np.array(idx, dtype=np.uint16)


def build_smoked_glass_shards_mesh() -> Dict[str, Any]:
    """Cinco paneles fracturados de vidrio ahumado biselado (inspiración Facet)."""
    shard_specs = [
        ([(-1.25, 0.72), (-0.32, 0.72), (-0.12, -0.35), (-0.52, -0.78), (-1.25, -0.78)], (0.0, 0.0, 0.06), (0.04, -0.05)),
        ([(-0.24, 0.72), (0.28, 0.72), (0.14, 0.04), (-0.08, -0.26)], (0.0, 0.02, 0.14), (-0.05, 0.06)),
        ([(0.36, 0.72), (1.02, 0.72), (0.72, -0.02), (0.20, 0.04)], (0.02, 0.0, 0.08), (0.06, 0.04)),
        ([(-0.44, -0.78), (-0.06, -0.32), (0.18, -0.02), (0.68, -0.08), (0.94, -0.78)], (0.0, -0.03, 0.10), (-0.04, -0.06)),
        ([(1.08, 0.72), (1.36, 0.72), (1.36, -0.78), (1.02, -0.78), (0.78, -0.06)], (0.04, 0.0, 0.16), (0.05, -0.07)),
    ]
    all_pos: List[np.ndarray] = []
    all_idx: List[np.ndarray] = []
    vertex_offset = 0
    for poly, off, tilt in shard_specs:
        pos, idx = _extrude_polygon(poly, depth=0.14, offset=off, tilt_xy=tilt)
        all_pos.append(pos)
        all_idx.append(idx + vertex_offset)
        vertex_offset += len(pos)
    positions = np.vstack(all_pos).astype(np.float32)
    indices = np.concatenate(all_idx).astype(np.uint16)
    normals = _compute_normals(positions, indices)
    return {
        "name": "FacetSmokedGlassShards",
        "positions": positions,
        "normals": normals,
        "indices": indices,
        "baseColorFactor": [0.11, 0.11, 0.15, 1.0],
        "metallicFactor": 0.68,
        "roughnessFactor": 0.24,
        "emissiveFactor": [0.06, 0.05, 0.12],
    }


def build_lathe_vessel_mesh(segments: int = 36) -> Dict[str, Any]:
    """Vasija de gres torneada en 3D con cuello estrecho (inspiración Kilnhouse)."""
    profile = [
        (0.02, -0.85),
        (0.36, -0.85),
        (0.56, -0.52),
        (0.64, -0.08),
        (0.52, 0.34),
        (0.24, 0.58),
        (0.18, 0.80),
        (0.25, 0.90),
        (0.19, 0.90),
        (0.14, 0.72),
    ]
    verts: List[List[float]] = []
    rings = len(profile)
    for r, y in profile:
        for s in range(segments):
            ang = (2.0 * math.pi * s) / segments
            verts.append([r * math.cos(ang), y, r * math.sin(ang)])
    positions = np.array(verts, dtype=np.float32)
    idx: List[int] = []
    for row in range(rings - 1):
        for s in range(segments):
            sn = (s + 1) % segments
            a = row * segments + s
            b = row * segments + sn
            c = (row + 1) * segments + s
            d = (row + 1) * segments + sn
            idx.extend([a, c, b, b, c, d])
    indices = np.array(idx, dtype=np.uint16)
    normals = _compute_normals(positions, indices)
    return {
        "name": "HaldenStonewareVessel",
        "positions": positions,
        "normals": normals,
        "indices": indices,
        "baseColorFactor": [0.68, 0.34, 0.19, 1.0],
        "metallicFactor": 0.08,
        "roughnessFactor": 0.58,
        "emissiveFactor": [0.09, 0.04, 0.01],
    }


def export_glb(mesh: Dict[str, Any], glb_path: str, js_bridge_path: str | None = None) -> Dict[str, Any]:
    """Escribe un archivo binario glTF 2.0 válido (.glb) y opcionalmente su puente JS."""
    positions: np.ndarray = mesh["positions"].astype("<f4")
    normals: np.ndarray = mesh["normals"].astype("<f4")
    indices: np.ndarray = mesh["indices"].astype("<u2")

    pos_bytes = _pad4(positions.tobytes())
    norm_bytes = _pad4(normals.tobytes())
    idx_bytes = _pad4(indices.tobytes())

    pos_offset = 0
    norm_offset = len(pos_bytes)
    idx_offset = norm_offset + len(norm_bytes)
    bin_blob = pos_bytes + norm_bytes + idx_bytes

    pmin = positions.min(axis=0).tolist()
    pmax = positions.max(axis=0).tolist()

    gltf = {
        "asset": {"version": "2.0", "generator": "Web Studio AI Visual Asset Engine 1.0"},
        "scene": 0,
        "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0, "name": mesh["name"]}],
        "materials": [
            {
                "name": f"{mesh['name']}PBR",
                "pbrMetallicRoughness": {
                    "baseColorFactor": mesh["baseColorFactor"],
                    "metallicFactor": mesh["metallicFactor"],
                    "roughnessFactor": mesh["roughnessFactor"],
                },
                "emissiveFactor": mesh.get("emissiveFactor", [0.0, 0.0, 0.0]),
                "doubleSided": True,
            }
        ],
        "meshes": [
            {
                "name": mesh["name"],
                "primitives": [
                    {
                        "attributes": {"POSITION": 0, "NORMAL": 1},
                        "indices": 2,
                        "material": 0,
                    }
                ],
            }
        ],
        "buffers": [{"byteLength": len(bin_blob)}],
        "bufferViews": [
            {"buffer": 0, "byteOffset": pos_offset, "byteLength": len(positions.tobytes()), "target": 34962},
            {"buffer": 0, "byteOffset": norm_offset, "byteLength": len(normals.tobytes()), "target": 34962},
            {"buffer": 0, "byteOffset": idx_offset, "byteLength": len(indices.tobytes()), "target": 34963},
        ],
        "accessors": [
            {
                "bufferView": 0,
                "componentType": 5126,
                "count": int(len(positions)),
                "type": "VEC3",
                "min": [round(float(x), 6) for x in pmin],
                "max": [round(float(x), 6) for x in pmax],
            },
            {
                "bufferView": 1,
                "componentType": 5126,
                "count": int(len(normals)),
                "type": "VEC3",
            },
            {
                "bufferView": 2,
                "componentType": 5123,
                "count": int(len(indices)),
                "type": "SCALAR",
            },
        ],
    }

    json_bytes = _pad4(json.dumps(gltf, separators=(",", ":")).encode("utf-8"), fill=b" ")
    total_len = 12 + 8 + len(json_bytes) + 8 + len(bin_blob)
    header = struct.pack("<4sII", b"glTF", 2, total_len)
    json_chunk = struct.pack("<I4s", len(json_bytes), b"JSON") + json_bytes
    bin_chunk = struct.pack("<I4s", len(bin_blob), b"BIN\x00") + bin_blob

    with open(glb_path, "wb") as handle:
        handle.write(header + json_chunk + bin_chunk)

    if js_bridge_path:
        payload = {
            "name": mesh["name"],
            "positions": [round(float(v), 4) for v in positions.reshape(-1)],
            "normals": [round(float(v), 4) for v in normals.reshape(-1)],
            "indices": [int(v) for v in indices.reshape(-1)],
            "baseColor": mesh["baseColorFactor"],
            "metallic": mesh["metallicFactor"],
            "roughness": mesh["roughnessFactor"],
        }
        with open(js_bridge_path, "w", encoding="utf-8") as handle:
            handle.write("window.__WS_GLB_MESH__ = " + json.dumps(payload, separators=(",", ":")) + ";\n")

    return {
        "vertices": int(len(positions)),
        "triangles": int(len(indices) // 3),
        "bytes": total_len,
    }


def build_solar_sphere_mesh(lat_seg: int = 18, lon_seg: int = 28, radius: float = 0.92) -> Dict[str, Any]:
    """Genera una esfera geodésica solar PBR con relieve convectivo para Heliora."""
    verts = []
    norms = []
    indices = []
    for i in range(lat_seg + 1):
        theta = math.pi * i / lat_seg
        sin_t = math.sin(theta)
        cos_t = math.cos(theta)
        for j in range(lon_seg):
            phi = 2.0 * math.pi * j / lon_seg
            bump = 1.0 + 0.032 * math.sin(6 * theta) * math.cos(5 * phi)
            nx = sin_t * math.cos(phi)
            ny = cos_t
            nz = sin_t * math.sin(phi)
            verts.append([nx * radius * bump, ny * radius * bump, nz * radius * bump])
            norms.append([nx, ny, nz])
    for i in range(lat_seg):
        for j in range(lon_seg):
            a = i * lon_seg + j
            b = i * lon_seg + (j + 1) % lon_seg
            c = (i + 1) * lon_seg + j
            d = (i + 1) * lon_seg + (j + 1) % lon_seg
            indices.extend([a, c, b, b, c, d])
    return {
        "name": "HelioraSolarCore",
        "positions": np.asarray(verts, dtype=np.float32),
        "normals": np.asarray(norms, dtype=np.float32),
        "indices": np.asarray(indices, dtype=np.uint16),
        "baseColorFactor": [1.0, 0.56, 0.14, 1.0],
        "metallicFactor": 0.15,
        "roughnessFactor": 0.35,
    }


def build_optical_prism_mesh() -> Dict[str, Any]:
    """Genera un prisma óptico triangular de cristal con biseles PBR para Halokit."""
    # Equilateral triangle cross-section extruded along Z with faceted sharp normals
    r = 0.88
    depth = 1.55
    tri = [
        (0.0, r * 0.95),
        (-r * 0.88, -r * 0.56),
        (r * 0.88, -r * 0.56),
    ]
    z0, z1 = -depth * 0.5, depth * 0.5
    verts: List[List[float]] = []
    norms: List[List[float]] = []
    indices: List[int] = []

    def add_tri(p0, p1, p2):
        v0, v1, v2 = np.array(p0), np.array(p1), np.array(p2)
        n = np.cross(v1 - v0, v2 - v0)
        ln = np.linalg.norm(n)
        n = n / ln if ln > 1e-6 else np.array([0.0, 1.0, 0.0])
        base = len(verts)
        verts.extend([p0, p1, p2])
        norms.extend([n.tolist(), n.tolist(), n.tolist()])
        indices.extend([base, base + 1, base + 2])

    # Front & back caps
    add_tri([tri[0][0], tri[0][1], z1], [tri[1][0], tri[1][1], z1], [tri[2][0], tri[2][1], z1])
    add_tri([tri[0][0], tri[0][1], z0], [tri[2][0], tri[2][1], z0], [tri[1][0], tri[1][1], z0])
    # 3 optical faces
    for k in range(3):
        a = tri[k]
        b = tri[(k + 1) % 3]
        p0 = [a[0], a[1], z0]
        p1 = [b[0], b[1], z0]
        p2 = [b[0], b[1], z1]
        p3 = [a[0], a[1], z1]
        add_tri(p0, p1, p2)
        add_tri(p0, p2, p3)

    return {
        "name": "HalokitOpticalPrism",
        "positions": np.asarray(verts, dtype=np.float32),
        "normals": np.asarray(norms, dtype=np.float32),
        "indices": np.asarray(indices, dtype=np.uint16),
        "baseColorFactor": [0.92, 0.96, 1.0, 0.86],
        "metallicFactor": 0.12,
        "roughnessFactor": 0.04,
    }


def build_couture_plinth_mesh(segments: int = 32) -> Dict[str, Any]:
    """Genera un plinto circular iluminado + silueta couture torneada PBR para Vellum."""
    profile = [
        (0.01, -0.88),
        (0.86, -0.88),
        (0.86, -0.74),
        (0.72, -0.72),
        (0.62, -0.68),
        (0.56, -0.35),
        (0.32, 0.05),
        (0.20, 0.28),
        (0.34, 0.56),
        (0.24, 0.78),
        (0.10, 0.88),
        (0.01, 0.90),
    ]
    verts = []
    norms = []
    indices = []
    rings = len(profile)
    for i, (r, y) in enumerate(profile):
        r_prev, y_prev = profile[max(0, i - 1)]
        r_next, y_next = profile[min(rings - 1, i + 1)]
        dr = r_next - r_prev
        dy = y_next - y_prev
        n_r = dy
        n_y = -dr
        ln = math.hypot(n_r, n_y) or 1.0
        n_r /= ln
        n_y /= ln
        for j in range(segments):
            ang = (2.0 * math.pi * j) / segments
            ca, sa = math.cos(ang), math.sin(ang)
            drape = 1.0 + (0.06 * math.sin(5 * ang) if -0.65 < y < 0.1 else 0.0)
            verts.append([r * drape * ca, y, r * drape * sa])
            norms.append([n_r * ca, n_y, n_r * sa])
    for i in range(rings - 1):
        for j in range(segments):
            a = i * segments + j
            b = i * segments + (j + 1) % segments
            c = (i + 1) * segments + j
            d = (i + 1) * segments + (j + 1) % segments
            indices.extend([a, b, d, a, d, c])
    return {
        "name": "VellumCouturePlinth",
        "positions": np.asarray(verts, dtype=np.float32),
        "normals": np.asarray(norms, dtype=np.float32),
        "indices": np.asarray(indices, dtype=np.uint16),
        "baseColorFactor": [0.22, 0.14, 0.38, 1.0],
        "metallicFactor": 0.35,
        "roughnessFactor": 0.24,
    }
