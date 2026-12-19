"""Visual Asset Engine 1.0 — análisis artístico, generación multimedia local, optimización y registro."""

from __future__ import annotations

import base64
import datetime
import io
import json
import os
import re
import shutil
import subprocess
import time
import uuid
from typing import Any, Dict, List, Optional

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from ai_editor import _save_new_version, ensure_initial_version
from content_safety import ContentRejected, MAX_IMAGE_PIXELS, sanitize_svg
from db import BASE_DIR, GENERATED_DIR, PROMPTS_ROOT, THUMBNAILS_DIR, get_conn, init_db
from glb_builder import build_lathe_vessel_mesh, build_smoked_glass_shards_mesh, export_glb
from pathsafe import PathRejected, ensure_dir, project_dir, project_file, safe_join, validate_slug

ASSET_SUBDIRS = ("images", "videos", "posters", "models", "textures", "icons", "fonts")
VALID_QUALITY_STATES = ("technically_integrated", "visually_approved", "pending_human_review")
VALIDATOR_SCRIPT = os.path.join(BASE_DIR, "validator.mjs")
PUPPETEER_NODE_PATH = os.environ.get(
    "WEB_STUDIO_PUPPETEER_NODE_PATH",
    r"C:\Users\user\.gemini\antigravity\brain\ba602a16-084b-46cb-94d1-ed462e4dc4e6\scratch\qa\node_modules",
)
PREVIEW_ORIGIN = os.environ.get("WEB_STUDIO_PREVIEW_ORIGIN", "http://127.0.0.1:8001")


def _now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def _find_bin(name: str) -> Optional[str]:
    found = shutil.which(name)
    if found:
        return found
    if name in ("ffmpeg", "ffprobe"):
        base = os.path.expanduser(
            r"~\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
        )
        if os.path.isdir(base):
            for root, _, files in os.walk(base):
                if f"{name}.exe" in files:
                    return os.path.join(root, f"{name}.exe")
    return None


def probe_hardware() -> Dict[str, Any]:
    """Consulta real de GPU (nvidia-smi), RAM y herramientas creativas locales."""
    gpu: Dict[str, Any] = {
        "available": False,
        "model": "none",
        "vram_total_mb": 0,
        "vram_used_mb": 0,
        "vram_free_mb": 0,
        "utilization_pct": 0,
    }
    try:
        proc = subprocess.run(
            [
                "nvidia-smi",
                "--query-gpu=name,memory.total,memory.used,memory.free,utilization.gpu",
                "--format=csv,noheader,nounits",
            ],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            parts = [p.strip() for p in proc.stdout.strip().splitlines()[0].split(",")]
            if len(parts) >= 5:
                gpu = {
                    "available": True,
                    "model": parts[0],
                    "vram_total_mb": int(float(parts[1])),
                    "vram_used_mb": int(float(parts[2])),
                    "vram_free_mb": int(float(parts[3])),
                    "utilization_pct": int(float(parts[4])),
                }
    except Exception:
        pass

    ram_total_mb, ram_free_mb = 0, 0
    try:
        proc = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "$o=Get-CimInstance Win32_OperatingSystem; \"$($o.TotalVisibleMemorySize),$($o.FreePhysicalMemory)\"",
            ],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if proc.returncode == 0 and "," in proc.stdout:
            tot_kb, free_kb = proc.stdout.strip().split(",", 1)
            ram_total_mb = round(int(tot_kb) / 1024)
            ram_free_mb = round(int(free_kb) / 1024)
    except Exception:
        pass

    ffmpeg = _find_bin("ffmpeg")
    ffprobe = _find_bin("ffprobe")
    blender = _find_bin("blender")
    ollama = _find_bin("ollama")
    comfy_present = any(os.path.isdir(p) for p in (r"C:\ComfyUI", os.path.expanduser(r"~\ComfyUI")))

    vram = gpu["vram_total_mb"]
    recommended = {
        "max_image_width_px": 1600 if vram <= 6144 else 2048,
        "mobile_image_width_px": 820,
        "max_video_height_px": 720 if vram <= 6144 else 1080,
        "max_concurrency": 1 if vram <= 6144 else 2,
        "video_codec": "libx264 (yuv420p) + vp9 webm",
    }
    return {
        "measured_at": _now(),
        "gpu": gpu,
        "ram_total_mb": ram_total_mb,
        "ram_free_mb": ram_free_mb,
        "tools": {
            "ffmpeg": bool(ffmpeg),
            "ffmpeg_path": ffmpeg or "",
            "ffprobe": bool(ffprobe),
            "blender": bool(blender),
            "comfyui": comfy_present,
            "ollama": bool(ollama),
            "python_pillow_numpy": True,
            "glb_pbr_exporter": True,
            "session_image_generator": True,
        },
        "recommended_profile": recommended,
    }


def _read_prompt_readonly(source_file: str) -> str:
    try:
        parts = [p for p in source_file.replace("\\", "/").split("/") if p not in ("", ".")]
        if not parts:
            return ""
        abs_path = safe_join(PROMPTS_ROOT, *parts)
    except PathRejected:
        return ""
    if not os.path.isfile(abs_path):
        return ""
    with open(abs_path, "r", encoding="utf-8", errors="ignore") as handle:
        return handle.read()


def extract_artistic_specification(row: Dict[str, Any], raw_text: str) -> Dict[str, Any]:
    """Extrae dirección artística y necesidades multimedia individuales sin exponer el prompt crudo."""
    low = raw_text.lower()
    techs = json.loads(row["technologies_json"])
    styles = json.loads(row["style_json"])
    anims = json.loads(row["animations_json"])
    colors = json.loads(row["colors_json"])
    comps = json.loads(row["visual_components_json"])
    cat = row["category"]
    rtype = row["resource_type"]

    # Lighting
    if any(k in low for k in ("golden hour", "sunset", "dawn", "sunlit", "morning sun", "sunbeam")):
        lighting = "natural_golden_directional"
    elif any(k in low for k in ("spotlight", "amber glow", "rim light", "softbox", "iridescen")):
        lighting = "studio_rim_dramatic"
    elif any(k in low for k in ("neon", "cyber", "bioluminesc", "glow")):
        lighting = "emissive_volumetric"
    elif any(k in low for k in ("minimal", "daylight", "editorial", "warm paper")):
        lighting = "soft_diffused_daylight"
    else:
        lighting = "balanced_studio_contrast"

    # Materials
    materials: List[str] = []
    for key, label in [
        ("glass|frosted|backdrop-filter|crystal|prism", "frosted_smoked_glass"),
        ("stoneware|clay|ceramic|terracotta|plaster|limewash", "artisanal_stoneware_plaster"),
        ("concrete|limestone|stone|oak|wood|linen", "architectural_concrete_oak_linen"),
        ("metal|chrome|steel|titanium|aluminum", "brushed_anodized_metal"),
        ("fabric|velvet|silk|leather|wool", "editorial_textile"),
        ("noise|grain|paper|watercolor|sketch", "analog_grain_paper"),
    ]:
        if re.search(key, low):
            materials.append(label)
    if not materials:
        materials.append("matte_digital_surface")

    # Camera & perspective
    if any(k in low for k in ("360", "turntable", "orbit")):
        camera_move = "orbital_turntable_360"
    elif any(k in low for k in ("scroll-scrub", "scroll", "lenis", "pinned", "parallax")):
        camera_move = "scroll_linked_parallax_glide"
    elif any(k in low for k in ("tilt", "cursor", "pointer", "raycast")):
        camera_move = "cursor_reactive_tilt"
    elif any(k in low for k in ("zoom", "dolly", "glide", "pan")):
        camera_move = "slow_cinematic_dolly"
    else:
        camera_move = "subtle_ambient_drift"

    perspective = (
        "3d_perspective_spatial"
        if any(k in low for k in ("three.js", "webgl", "fov", "camera", "isometric", "spatial"))
        else "wide_cinematic_2d"
        if any(k in low for k in ("h-screen", "full-bleed", "cliff", "horizon", "panoramic"))
        else "editorial_grid_frontal"
    )

    realism = (
        "photorealistic_editorial"
        if any(k in low for k in ("photoreal", "photo", ".mp4", "kling", "higgs", "interior", "villa", "vessel"))
        else "pbr_3d_rendered"
        if any(k in low for k in ("three.js", "webgl", "pbr", "meshphysical", "blender", "glb"))
        else "stylized_graphic_ui"
    )

    # Individualized asset needs (never assuming every page needs the same set)
    needs: List[str] = []
    if re.search(r"photo|image|still|portrait|cliff|living room|villa|interior|editorial", low):
        needs.append("photography")
    if re.search(r"backdrop|full-bleed|hero|alcove|horizon|background|stage", low):
        needs.append("background")
    if re.search(r"noise|grain|plaster|paper|texture|roughness|linen|concrete", low):
        needs.append("texture")
    if re.search(r"sketch|illustration|watercolor|vector|line art|artwork", low):
        needs.append("illustration")
    if re.search(r"three\.js|webgl|glb|gltf|extrudegeometry|3d|turntable|mesh|shader", low) or "3D" in cat:
        needs.append("model_3d")
    if re.search(r"\.mp4|video|kling|ltx|magi|autoplay loop|cinematic|clip|scrub", low):
        needs.append("video")
        needs.append("poster")
        needs.append("cinematic_sequence")
    if "Commerce" in cat or re.search(r"product|shop|vessel|bottle|eyewear|shoe|garment|price|cart", low):
        needs.append("product_photo")
    if re.search(r"icon|lucide|svg|tab bar|rail|badge", low) or rtype in ("Dashboard", "Aplicación"):
        needs.append("icon")
    if anims or re.search(r"framer|gsap|lenis|transition|stagger|reveal", low):
        needs.append("animation")
    if re.search(r"cursor|tilt|hover|drag|slider|dial|shatter|raycast|interactive|canvas", low):
        needs.append("interactive_effect")
    needs = list(dict.fromkeys(needs)) or ["background", "icon", "animation"]

    external_media_refs = len(re.findall(r"https?://[^\s)\"'>]+\.(?:mp4|webm|png|jpg|jpeg|webp|glb|gltf)", raw_text, re.I))
    external_media_refs += len(re.findall(r"cloudfront\.net|images\.higgs\.ai", raw_text, re.I))

    q_status = row.get("quality_status") or "pending"
    if q_status == "pending_specialized_media":
        priority = "P1_specialized_media"
    elif q_status == "pending_human_review":
        priority = "P2_human_review"
    elif external_media_refs > 0 or "video" in needs or "model_3d" in needs:
        priority = "P2_high_visual_impact"
    else:
        priority = "P3_visual_upgrade"

    cinematic_traits = []
    if "video" in needs:
        cinematic_traits.append("looping_ambient_or_scrub_video")
    if "analog_grain_paper" in materials:
        cinematic_traits.append("film_grain_overlay")
    if lighting in ("natural_golden_directional", "studio_rim_dramatic"):
        cinematic_traits.append("high_dynamic_rim_lighting")
    if "scroll_linked_parallax_glide" == camera_move:
        cinematic_traits.append("scroll_driven_narrative")

    spec = {
        "prompt_id": row["id"],
        "project_slug": row.get("preview_slug"),
        "name": row["name"],
        "category": cat,
        "resource_type": rtype,
        "visual_style": styles or [cat],
        "palette": colors[:6] if colors else ["#0B0B0D", "#F3EFEA", "#22D3EE"],
        "lighting_type": lighting,
        "materials": materials,
        "perspective": perspective,
        "composition": (
            "full_bleed_hero_overlay"
            if "background" in needs and "video" in needs
            else "spatial_floating_glass_hud"
            if rtype in ("Dashboard", "Aplicación")
            else "editorial_asymmetric_showcase"
        ),
        "framing": {
            "desktop": "16:9 wide with clean typographic safe-zone",
            "mobile": "4:5 / 9:16 subject-centered crop",
        },
        "depth_layers": 3 if ("model_3d" in needs or "scroll_linked_parallax_glide" == camera_move) else 2,
        "camera_movement": camera_move,
        "realism_level": realism,
        "cinematic_traits": cinematic_traits or ["clean_editorial_motion"],
        "aspect_ratios": ["16:9", "4:3", "9:16"] if ("video" in needs or "photography" in needs) else ["16:9", "1:1"],
        "scroll_behavior": (
            "pinned_scroll_scrub"
            if re.search(r"sticky|pinned|scrub|330vh|usescroll", low)
            else "smooth_stagger_reveal"
            if "Stagger Reveal" in anims or "lenis" in low
            else "single_viewport_interactive"
            if re.search(r"never scrolls|single-screen|100vh", low)
            else "standard_editorial_scroll"
        ),
        "required_assets": needs,
        "technologies_detected": techs,
        "visual_components": comps[:8],
        "external_media_mentions_detected": external_media_refs,
        "original_rights_policy": "Prompts originales privados en solo lectura. Todos los activos generados son 100% originales sin hotlinks externos.",
        "priority_tier": priority,
    }
    return spec


def analyze_all_prompts() -> Dict[str, Any]:
    """Analiza individualmente los 388 prompts únicos y persiste su especificación artística en SQLite."""
    init_db()
    t0 = time.perf_counter()
    conn = get_conn()
    rows = conn.execute("SELECT * FROM prompts WHERE duplicate_of IS NULL ORDER BY name ASC").fetchall()

    need_counts: Dict[str, int] = {}
    priority_counts: Dict[str, int] = {}
    now = _now()

    for row in rows:
        rd = dict(row)
        raw_text = _read_prompt_readonly(rd["source_file"])
        spec = extract_artistic_specification(rd, raw_text)
        for n in spec["required_assets"]:
            need_counts[n] = need_counts.get(n, 0) + 1
        pr = spec["priority_tier"]
        priority_counts[pr] = priority_counts.get(pr, 0) + 1

        existing = conn.execute("SELECT quality_status FROM visual_specs WHERE prompt_id = ?", (rd["id"],)).fetchone()
        q_stat = existing["quality_status"] if existing else "pending_human_review"

        conn.execute(
            """
            INSERT INTO visual_specs (prompt_id, project_slug, priority_tier, spec_json, needs_json, quality_status, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(prompt_id) DO UPDATE SET
                project_slug=excluded.project_slug,
                priority_tier=excluded.priority_tier,
                spec_json=excluded.spec_json,
                needs_json=excluded.needs_json,
                updated_at=excluded.updated_at
            """,
            (
                rd["id"],
                rd.get("preview_slug"),
                pr,
                json.dumps(spec, ensure_ascii=False),
                json.dumps(spec["required_assets"], ensure_ascii=False),
                q_stat,
                now,
            ),
        )

    conn.commit()
    conn.close()
    return {
        "analyzed_unique_prompts": len(rows),
        "duration_ms": round((time.perf_counter() - t0) * 1000),
        "priority_breakdown": priority_counts,
        "asset_needs_breakdown": dict(sorted(need_counts.items(), key=lambda kv: kv[1], reverse=True)),
    }


def ensure_project_asset_tree(slug: str) -> str:
    slug = validate_slug(slug)
    pdir = project_dir(slug, create=True)
    ensure_dir(GENERATED_DIR, slug, "components")
    for sub in ASSET_SUBDIRS:
        ensure_dir(GENERATED_DIR, slug, "assets", sub)
    return pdir


def register_visual_asset(
    *,
    asset_id: str,
    source_prompt_id: str,
    project_slug: str,
    asset_type: str,
    generation_prompt: str,
    engine_used: str,
    model_used: str,
    resolution: str,
    duration_sec: float,
    size_bytes: int,
    fmt: str,
    local_path: str,
    provenance_and_rights: str = "Original generado localmente para Web Studio AI (uso comercial interno autorizado, 0 activos de terceros)",
    integration_status: str = "integrated",
    quality_status: str = "pending_human_review",
    hardware_metrics: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    init_db()
    if quality_status not in VALID_QUALITY_STATES:
        raise ValueError(f"Estado de calidad no válido: {quality_status}")
    now = _now()
    hw = hardware_metrics or {}
    conn = get_conn()
    conn.execute(
        """
        INSERT INTO visual_assets (
            id, source_prompt_id, project_slug, asset_type, generation_prompt,
            engine_used, model_used, resolution, duration_sec, size_bytes, format,
            local_path, provenance_and_rights, integration_status, quality_status,
            hardware_metrics_json, created_at, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET
            asset_type=excluded.asset_type,
            generation_prompt=excluded.generation_prompt,
            engine_used=excluded.engine_used,
            model_used=excluded.model_used,
            resolution=excluded.resolution,
            duration_sec=excluded.duration_sec,
            size_bytes=excluded.size_bytes,
            format=excluded.format,
            local_path=excluded.local_path,
            provenance_and_rights=excluded.provenance_and_rights,
            integration_status=excluded.integration_status,
            quality_status=excluded.quality_status,
            hardware_metrics_json=excluded.hardware_metrics_json,
            updated_at=excluded.updated_at
        """,
        (
            asset_id,
            source_prompt_id,
            project_slug,
            asset_type,
            generation_prompt,
            engine_used,
            model_used,
            resolution,
            float(duration_sec),
            int(size_bytes),
            fmt,
            local_path,
            provenance_and_rights,
            integration_status,
            quality_status,
            json.dumps(hw, ensure_ascii=False),
            now,
            now,
        ),
    )
    conn.commit()
    conn.close()
    return {
        "id": asset_id,
        "source_prompt_id": source_prompt_id,
        "project_slug": project_slug,
        "asset_type": asset_type,
        "generation_prompt": generation_prompt,
        "engine_used": engine_used,
        "model_used": model_used,
        "resolution": resolution,
        "duration_sec": duration_sec,
        "size_bytes": size_bytes,
        "format": fmt,
        "local_path": local_path,
        "provenance_and_rights": provenance_and_rights,
        "integration_status": integration_status,
        "quality_status": quality_status,
        "hardware_metrics": hw,
    }


def optimize_image_to_webp(
    src_path: str,
    slug: str,
    subdir: str,
    stem: str,
    *,
    max_width: int = 1600,
    quality: int = 84,
    make_mobile: bool = False,
) -> Dict[str, Any]:
    """Optimiza una imagen local a WebP (escritorio y opcionalmente móvil)."""
    ensure_project_asset_tree(slug)
    Image.MAX_IMAGE_PIXELS = MAX_IMAGE_PIXELS
    t0 = time.perf_counter()
    with Image.open(src_path) as im:
        im = im.convert("RGB")
        w, h = im.size
        if w > max_width:
            nh = max(1, round(h * (max_width / w)))
            im_desk = im.resize((max_width, nh), Image.Resampling.LANCZOS)
        else:
            im_desk = im.copy()
        dw, dh = im_desk.size
        desk_rel = f"assets/{subdir}/{stem}.webp"
        desk_abs = project_file(slug, "assets", subdir, f"{stem}.webp")
        im_desk.save(desk_abs, format="WEBP", quality=quality, method=6)
        desk_bytes = os.path.getsize(desk_abs)

        mobile_info = None
        if make_mobile:
            # Subject-centered 4:5 mobile framing
            target_ratio = 4 / 5
            cur_ratio = w / h
            if cur_ratio > target_ratio:
                crop_w = int(h * target_ratio)
                left = max(0, (w - crop_w) // 2)
                cropped = im.crop((left, 0, left + crop_w, h))
            else:
                cropped = im.copy()
            mw = min(820, cropped.size[0])
            mh = max(1, round(cropped.size[1] * (mw / cropped.size[0])))
            im_mob = cropped.resize((mw, mh), Image.Resampling.LANCZOS)
            mob_rel = f"assets/{subdir}/{stem}-mobile.webp"
            mob_abs = project_file(slug, "assets", subdir, f"{stem}-mobile.webp")
            im_mob.save(mob_abs, format="WEBP", quality=80, method=6)
            mobile_info = {
                "local_path": mob_rel,
                "resolution": f"{mw}x{mh}",
                "size_bytes": os.path.getsize(mob_abs),
                "format": "WEBP",
            }

    return {
        "local_path": desk_rel,
        "abs_path": desk_abs,
        "resolution": f"{dw}x{dh}",
        "size_bytes": desk_bytes,
        "format": "WEBP",
        "duration_ms": round((time.perf_counter() - t0) * 1000),
        "mobile": mobile_info,
    }


def _probe_video(abs_path: str) -> Dict[str, Any]:
    ffprobe = _find_bin("ffprobe")
    if not ffprobe or not os.path.isfile(abs_path):
        return {"duration_sec": 0.0, "resolution": ""}
    proc = subprocess.run(
        [
            ffprobe,
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height:format=duration",
            "-of",
            "json",
            abs_path,
        ],
        capture_output=True,
        text=True,
        timeout=10,
    )
    if proc.returncode != 0:
        return {"duration_sec": 0.0, "resolution": ""}
    data = json.loads(proc.stdout)
    streams = data.get("streams") or [{}]
    w = streams[0].get("width", 0)
    h = streams[0].get("height", 0)
    dur = float((data.get("format") or {}).get("duration") or 0.0)
    return {"duration_sec": round(dur, 2), "resolution": f"{w}x{h}" if w and h else ""}


def generate_cinematic_video(
    src_image: str,
    slug: str,
    stem: str,
    *,
    mode: str = "dolly_in",
    second_image: Optional[str] = None,
    duration_sec: int = 6,
    fps: int = 24,
    width: int = 1280,
    height: int = 720,
    also_webm: bool = True,
) -> Dict[str, Any]:
    """Sintetiza video MP4 H.264 (+ WebM opcional) y póster WebP local usando FFmpeg."""
    ffmpeg = _find_bin("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("FFmpeg no está disponible en el entorno local")
    ensure_project_asset_tree(slug)
    t0 = time.perf_counter()

    mp4_rel = f"assets/videos/{stem}.mp4"
    mp4_abs = project_file(slug, "assets", "videos", f"{stem}.mp4")
    poster_rel = f"assets/posters/{stem}-poster.webp"
    poster_abs = project_file(slug, "assets", "posters", f"{stem}-poster.webp")
    frames = duration_sec * fps

    if mode == "morph_transition" and second_image and os.path.isfile(second_image):
        # Smooth architectural build transition: sketch -> warm finished villa with slow glide
        seg_sec = max(3, int(round(duration_sec * 0.62)))
        seg_frames = seg_sec * fps
        xfade_dur = 1.6
        offset = max(1.0, seg_sec - xfade_dur)
        fc = (
            f"[0:v]scale={width*2}:{height*2}:force_original_aspect_ratio=increase,"
            f"crop={width*2}:{height*2},"
            f"zoompan=z='min(1.08,1+0.0007*on)':x='iw/2-(iw/zoom/2)+on*0.25':y='ih/2-(ih/zoom/2)':d={seg_frames}:s={width}x{height}:fps={fps},settb=1/{fps},format=yuv420p[v0];"
            f"[1:v]scale={width*2}:{height*2}:force_original_aspect_ratio=increase,"
            f"crop={width*2}:{height*2},"
            f"zoompan=z='min(1.10,1+0.0008*on)':x='iw/2-(iw/zoom/2)-on*0.30':y='ih/2-(ih/zoom/2)':d={seg_frames}:s={width}x{height}:fps={fps},settb=1/{fps},format=yuv420p[v1];"
            f"[v0][v1]xfade=transition=smoothleft:duration={xfade_dur:.2f}:offset={offset:.2f},format=yuv420p[out]"
        )
        cmd = [
            ffmpeg, "-y",
            "-i", src_image,
            "-i", second_image,
            "-filter_complex", fc,
            "-map", "[out]",
            "-t", str(duration_sec),
            "-c:v", "libx264", "-preset", "medium", "-crf", "24",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an",
            mp4_abs,
        ]
    else:
        # Smooth Ken Burns / atmospheric lighting sweep
        if mode == "ambient_pan":
            zp = f"zoompan=z='1.06+0.02*sin(on/{frames}*PI)':x='iw/2-(iw/zoom/2)+sin(on/{frames}*2*PI)*24':y='ih/2-(ih/zoom/2)':d={frames}:s={width}x{height}:fps={fps}"
        elif mode == "spotlight_sweep":
            zp = f"zoompan=z='1.04+0.05*(on/{frames})':x='iw/2-(iw/zoom/2)-20+40*(on/{frames})':y='ih/2-(ih/zoom/2)':d={frames}:s={width}x{height}:fps={fps}"
        else:
            zp = f"zoompan=z='min(1.12,1.0+0.0008*on)':x='iw/2-(iw/zoom/2)+on*0.18':y='ih/2-(ih/zoom/2)-on*0.08':d={frames}:s={width}x{height}:fps={fps}"
        vf = (
            f"scale={width*2}:{height*2}:force_original_aspect_ratio=increase,"
            f"crop={width*2}:{height*2},{zp},eq=contrast=1.03:saturation=1.04,format=yuv420p"
        )
        cmd = [
            ffmpeg, "-y",
            "-i", src_image,
            "-t", str(duration_sec),
            "-vf", vf,
            "-c:v", "libx264", "-preset", "medium", "-crf", "24",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an",
            mp4_abs,
        ]

    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg MP4 falló: {proc.stderr[-300:]}")

    # Generate WebP poster directly from the source frame
    with Image.open(src_image) as pim:
        pim = pim.convert("RGB")
        pim.thumbnail((width, height), Image.Resampling.LANCZOS)
        pim.save(poster_abs, format="WEBP", quality=82, method=6)

    webm_info = None
    if also_webm:
        webm_rel = f"assets/videos/{stem}.webm"
        webm_abs = project_file(slug, "assets", "videos", f"{stem}.webm")
        wproc = subprocess.run(
            [
                ffmpeg, "-y", "-i", mp4_abs,
                "-c:v", "libvpx-vp9", "-crf", "33", "-b:v", "0",
                "-deadline", "realtime", "-cpu-used", "5", "-an",
                webm_abs,
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )
        if wproc.returncode == 0 and os.path.isfile(webm_abs):
            webm_info = {
                "local_path": webm_rel,
                "size_bytes": os.path.getsize(webm_abs),
                "format": "WEBM",
            }

    meta = _probe_video(mp4_abs)
    return {
        "local_path": mp4_rel,
        "abs_path": mp4_abs,
        "resolution": meta["resolution"] or f"{width}x{height}",
        "duration_sec": meta["duration_sec"] or float(duration_sec),
        "size_bytes": os.path.getsize(mp4_abs),
        "format": "MP4",
        "poster": {
            "local_path": poster_rel,
            "size_bytes": os.path.getsize(poster_abs),
            "resolution": meta["resolution"] or f"{width}x{height}",
            "format": "WEBP",
        },
        "webm": webm_info,
        "duration_ms": round((time.perf_counter() - t0) * 1000),
    }


def generate_procedural_texture(slug: str, stem: str, style: str = "film_grain", size: int = 512) -> Dict[str, Any]:
    """Genera textura procedural tileable propia (grano cinematográfico, yeso o vidrio)."""
    ensure_project_asset_tree(slug)
    rng = np.random.default_rng(abs(hash(f"{slug}:{stem}:{style}")) % (2**32))
    if style == "plaster":
        base = rng.normal(38, 12, (size, size, 3)).clip(12, 78).astype(np.uint8)
        im = Image.fromarray(base, "RGB").filter(ImageFilter.GaussianBlur(radius=1.2))
    elif style == "paper_sand":
        r = rng.normal(234, 6, (size, size)).clip(210, 248)
        g = rng.normal(224, 6, (size, size)).clip(200, 240)
        b = rng.normal(210, 7, (size, size)).clip(186, 228)
        im = Image.fromarray(np.stack([r, g, b], axis=-1).astype(np.uint8), "RGB")
    else:
        noise = rng.normal(128, 34, (size, size)).clip(0, 255).astype(np.uint8)
        im = Image.fromarray(np.stack([noise, noise, noise], axis=-1), "RGB")

    rel = f"assets/textures/{stem}.webp"
    abs_path = project_file(slug, "assets", "textures", f"{stem}.webp")
    im.save(abs_path, format="WEBP", quality=78, method=6)
    return {
        "local_path": rel,
        "resolution": f"{size}x{size}",
        "size_bytes": os.path.getsize(abs_path),
        "format": "WEBP",
    }


def write_safe_svg_icon(slug: str, filename: str, svg_markup: str) -> Dict[str, Any]:
    ensure_project_asset_tree(slug)
    cleaned = sanitize_svg(svg_markup.encode("utf-8"))
    rel = f"assets/icons/{filename}"
    abs_path = project_file(slug, "assets", "icons", filename)
    with open(abs_path, "wb") as handle:
        handle.write(cleaned)
    return {
        "local_path": rel,
        "resolution": "vector",
        "size_bytes": len(cleaned),
        "format": "SVG",
    }


def capture_preview_snapshot(slug: str, out_png_path: str, mobile_png_path: Optional[str] = None) -> Dict[str, Any]:
    """Captura PNG real (escritorio y móvil opcional) y valida Desktop/Tablet/Mobile en Chrome headless contra 8001."""
    slug = validate_slug(slug)
    if not os.path.isfile(VALIDATOR_SCRIPT):
        return {"ok": False, "error": "validator.mjs no disponible"}
    url = f"{PREVIEW_ORIGIN}/p/{slug}/index.html"
    env = os.environ.copy()
    env["NODE_PATH"] = PUPPETEER_NODE_PATH
    cmd = ["node", VALIDATOR_SCRIPT, url, out_png_path]
    if mobile_png_path:
        cmd.append(mobile_png_path)
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=45,
        env=env,
    )
    lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
    if not lines:
        return {"ok": False, "error": proc.stderr[-300:]}
    try:
        return json.loads(lines[-1])
    except Exception:
        return {"ok": False, "error": lines[-1][:300]}


def write_project_visual_manifests(slug: str, prompt_id: str, spec: Dict[str, Any], comparison: Dict[str, Any]) -> Dict[str, Any]:
    """Escribe visual_specification.json, asset_manifest.json y README.md dentro del proyecto."""
    slug = validate_slug(slug)
    ensure_project_asset_tree(slug)
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM visual_assets WHERE project_slug = ? ORDER BY asset_type, id",
        (slug,),
    ).fetchall()
    conn.close()

    assets = []
    for r in rows:
        item = dict(r)
        item["hardware_metrics"] = json.loads(item.pop("hardware_metrics_json") or "{}")
        assets.append(item)

    spec_path = project_file(slug, "visual_specification.json")
    with open(spec_path, "w", encoding="utf-8") as handle:
        json.dump(spec, handle, ensure_ascii=False, indent=2)

    manifest = {
        "schema_version": "1.0",
        "project_slug": slug,
        "source_prompt_id": prompt_id,
        "generated_at": _now(),
        "total_assets": len(assets),
        "total_bytes": sum(a["size_bytes"] for a in assets),
        "before_after": comparison,
        "assets": assets,
    }
    manifest_path = project_file(slug, "asset_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as handle:
        json.dump(manifest, handle, ensure_ascii=False, indent=2)

    readme = (
        f"# {spec.get('name', slug)} — Web Studio AI Visual Asset Engine 1.0\n\n"
        f"- **Proyecto:** `{slug}`\n"
        f"- **Categoría:** {spec.get('category', '')}\n"
        f"- **Activos locales incluidos:** `{len(assets)}` (`{round(manifest['total_bytes']/1024, 1)} KB`)\n"
        "- **Privacidad y derechos:** Todos los recursos multimedia en `assets/` son originales y locales (`0` hotlinks externos).\n\n"
        "## Ejecución independiente\n\n"
        "```bash\npython -m http.server 8080\n```\n\n"
        "Abrir `http://localhost:8080/`.\n"
    )
    with open(project_file(slug, "README.md"), "w", encoding="utf-8") as handle:
        handle.write(readme)

    return manifest


def get_project_visual_bundle(slug_or_prompt_id: str) -> Dict[str, Any]:
    """Devuelve especificación artística, activos, comparativa antes/después y versiones de un diseño."""
    init_db()
    conn = get_conn()
    spec_row = conn.execute(
        "SELECT * FROM visual_specs WHERE project_slug = ? OR prompt_id = ?",
        (slug_or_prompt_id, slug_or_prompt_id),
    ).fetchone()
    if not spec_row:
        conn.close()
        raise ValueError("Especificación visual no encontrada")

    slug = spec_row["project_slug"]
    prompt_id = spec_row["prompt_id"]
    assets_rows = conn.execute(
        "SELECT * FROM visual_assets WHERE project_slug = ? OR source_prompt_id = ? ORDER BY created_at DESC",
        (slug or "", prompt_id),
    ).fetchall()
    conn.close()

    assets = []
    for r in assets_rows:
        item = dict(r)
        item["hardware_metrics"] = json.loads(item.pop("hardware_metrics_json") or "{}")
        if slug:
            item["preview_url"] = f"{PREVIEW_ORIGIN}/p/{slug}/{item['local_path']}"
        assets.append(item)

    before_after: Dict[str, Any] = {}
    if slug:
        try:
            mpath = project_file(validate_slug(slug), "asset_manifest.json")
            if os.path.isfile(mpath):
                with open(mpath, encoding="utf-8") as handle:
                    before_after = json.load(handle).get("before_after") or {}
        except PathRejected:
            pass

    return {
        "prompt_id": prompt_id,
        "project_slug": slug,
        "priority_tier": spec_row["priority_tier"],
        "quality_status": spec_row["quality_status"],
        "specification": json.loads(spec_row["spec_json"]),
        "required_assets": json.loads(spec_row["needs_json"]),
        "assets": assets,
        "before_after": before_after,
        "updated_at": spec_row["updated_at"],
    }


def update_visual_specification(slug_or_prompt_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
    """Actualiza la especificación artística de un recurso sin perder el historial."""
    bundle = get_project_visual_bundle(slug_or_prompt_id)
    spec = dict(bundle["specification"])
    allowed = {
        "lighting_type", "materials", "perspective", "composition",
        "camera_movement", "realism_level", "scroll_behavior",
        "palette", "cinematic_traits", "required_assets",
    }
    for k, v in updates.items():
        if k in allowed and v is not None:
            spec[k] = v
    now = _now()
    conn = get_conn()
    conn.execute(
        "UPDATE visual_specs SET spec_json = ?, needs_json = ?, updated_at = ? WHERE prompt_id = ?",
        (
            json.dumps(spec, ensure_ascii=False),
            json.dumps(spec.get("required_assets") or [], ensure_ascii=False),
            now,
            bundle["prompt_id"],
        ),
    )
    conn.commit()
    conn.close()

    slug = bundle["project_slug"]
    if slug:
        try:
            spec_path = project_file(validate_slug(slug), "visual_specification.json")
            if os.path.isdir(os.path.dirname(spec_path)):
                with open(spec_path, "w", encoding="utf-8") as handle:
                    json.dump(spec, handle, ensure_ascii=False, indent=2)
        except PathRejected:
            pass
    return get_project_visual_bundle(bundle["prompt_id"])


def update_asset_quality_status(asset_id: str, quality_status: str) -> Dict[str, Any]:
    if quality_status not in VALID_QUALITY_STATES:
        raise ValueError(f"Estado no válido. Usar: {', '.join(VALID_QUALITY_STATES)}")
    init_db()
    conn = get_conn()
    row = conn.execute("SELECT * FROM visual_assets WHERE id = ?", (asset_id,)).fetchone()
    if not row:
        conn.close()
        raise ValueError("Activo visual no encontrado")
    now = _now()
    conn.execute(
        "UPDATE visual_assets SET quality_status = ?, updated_at = ? WHERE id = ?",
        (quality_status, now, asset_id),
    )
    conn.commit()
    updated = dict(conn.execute("SELECT * FROM visual_assets WHERE id = ?", (asset_id,)).fetchone())
    conn.close()
    updated["hardware_metrics"] = json.loads(updated.pop("hardware_metrics_json") or "{}")
    return updated


def replace_image_asset(asset_id: str, filename: str, content_base64: str) -> Dict[str, Any]:
    """Sustituye una imagen validándola tras decodificarla, sin aceptar payloads corruptos ni rutas externas."""
    init_db()
    conn = get_conn()
    row = conn.execute("SELECT * FROM visual_assets WHERE id = ?", (asset_id,)).fetchone()
    conn.close()
    if not row:
        raise ValueError("Activo visual no encontrado")
    slug = validate_slug(row["project_slug"])
    if row["asset_type"] not in ("image", "poster", "texture", "product_photo", "background"):
        raise ValueError("Solo se pueden sustituir activos de imagen con esta operación")

    try:
        raw = base64.b64decode(content_base64, validate=True)
    except Exception as exc:
        raise ContentRejected("Imagen base64 no válida") from exc
    if len(raw) > 4 * 1024 * 1024:
        raise ContentRejected("La imagen supera el límite de 4 MB")

    Image.MAX_IMAGE_PIXELS = MAX_IMAGE_PIXELS
    try:
        with Image.open(io.BytesIO(raw)) as im:
            im.load()
            w, h = im.size
            if w < 16 or h < 16 or w * h > MAX_IMAGE_PIXELS:
                raise ContentRejected("Dimensiones de imagen fuera de rango")
            rgb = im.convert("RGB")
            if w > 1600:
                rgb = rgb.resize((1600, max(1, round(h * (1600 / w)))), Image.Resampling.LANCZOS)
            nw, nh = rgb.size
            rel_parts = [p for p in row["local_path"].split("/") if p]
            target_abs = project_file(slug, *rel_parts)
            rgb.save(target_abs, format="WEBP", quality=84, method=6)
            new_bytes = os.path.getsize(target_abs)
    except ContentRejected:
        raise
    except Exception as exc:
        raise ContentRejected("Archivo de imagen corrupto o formato no permitido") from exc

    return register_visual_asset(
        asset_id=row["id"],
        source_prompt_id=row["source_prompt_id"],
        project_slug=slug,
        asset_type=row["asset_type"],
        generation_prompt=f"Reemplazo manual verificado ({os.path.basename(filename)})",
        engine_used="operator_upload_webp_optimizer",
        model_used="pillow_webp",
        resolution=f"{nw}x{nh}",
        duration_sec=0.0,
        size_bytes=new_bytes,
        fmt="WEBP",
        local_path=row["local_path"],
        integration_status="integrated",
        quality_status="pending_human_review",
    )


def regenerate_visual_asset(asset_id: str) -> Dict[str, Any]:
    """Regenera un activo procedural/video/3D/textura registrado conservando trazabilidad."""
    init_db()
    conn = get_conn()
    row = conn.execute("SELECT * FROM visual_assets WHERE id = ?", (asset_id,)).fetchone()
    conn.close()
    if not row:
        raise ValueError("Activo visual no encontrado")
    slug = validate_slug(row["project_slug"])
    atype = row["asset_type"]
    rel = row["local_path"]
    stem = os.path.splitext(os.path.basename(rel))[0]

    if atype == "texture":
        res = generate_procedural_texture(slug, stem, style="film_grain", size=512)
        return register_visual_asset(
            asset_id=row["id"],
            source_prompt_id=row["source_prompt_id"],
            project_slug=slug,
            asset_type=atype,
            generation_prompt=row["generation_prompt"],
            engine_used="python_numpy_pillow",
            model_used="procedural_texture_v1",
            resolution=res["resolution"],
            duration_sec=0.0,
            size_bytes=res["size_bytes"],
            fmt="WEBP",
            local_path=res["local_path"],
            quality_status="pending_human_review",
        )
    if atype == "model_3d":
        glb_abs = project_file(slug, *rel.split("/"))
        js_abs = os.path.splitext(glb_abs)[0] + ".js"
        mesh = build_smoked_glass_shards_mesh() if "facet" in slug else build_lathe_vessel_mesh()
        info = export_glb(mesh, glb_abs, js_bridge_path=js_abs)
        return register_visual_asset(
            asset_id=row["id"],
            source_prompt_id=row["source_prompt_id"],
            project_slug=slug,
            asset_type="model_3d",
            generation_prompt=row["generation_prompt"],
            engine_used="python_numpy_gltf2",
            model_used="procedural_pbr_glb_v1",
            resolution=f"{info['vertices']}v/{info['triangles']}t",
            duration_sec=0.0,
            size_bytes=info["bytes"],
            fmt="GLB",
            local_path=rel,
            quality_status="pending_human_review",
        )
    if atype == "video":
        # Regenerate video from first available image asset in this project
        conn = get_conn()
        img_row = conn.execute(
            "SELECT local_path FROM visual_assets WHERE project_slug = ? AND asset_type IN ('image','background','product_photo') LIMIT 1",
            (slug,),
        ).fetchone()
        conn.close()
        if not img_row:
            raise ValueError("No hay imagen base para regenerar el video")
        src_img = project_file(slug, *img_row["local_path"].split("/"))
        vid = generate_cinematic_video(src_img, slug, stem, mode="ambient_pan", duration_sec=6, also_webm=True)
        return register_visual_asset(
            asset_id=row["id"],
            source_prompt_id=row["source_prompt_id"],
            project_slug=slug,
            asset_type="video",
            generation_prompt=row["generation_prompt"],
            engine_used="ffmpeg_8.1_libx264",
            model_used="ken_burns_cinematic_v1",
            resolution=vid["resolution"],
            duration_sec=vid["duration_sec"],
            size_bytes=vid["size_bytes"],
            fmt="MP4",
            local_path=vid["local_path"],
            quality_status="pending_human_review",
        )
    # Image/poster fallback: re-optimize existing file with fresh quality pass
    abs_path = project_file(slug, *rel.split("/"))
    if not os.path.isfile(abs_path):
        raise ValueError("El archivo de origen del activo no existe en disco")
    with Image.open(abs_path) as im:
        im = im.convert("RGB")
        w, h = im.size
        im.save(abs_path, format="WEBP", quality=86, method=6)
    return register_visual_asset(
        asset_id=row["id"],
        source_prompt_id=row["source_prompt_id"],
        project_slug=slug,
        asset_type=atype,
        generation_prompt=row["generation_prompt"],
        engine_used="pillow_webp_reoptimizer",
        model_used="webp_method6",
        resolution=f"{w}x{h}",
        duration_sec=0.0,
        size_bytes=os.path.getsize(abs_path),
        fmt="WEBP",
        local_path=rel,
        quality_status="pending_human_review",
    )


def list_reusable_assets(limit: int = 80) -> Dict[str, Any]:
    """Lista activos originales locales reutilizables en Design Composer."""
    init_db()
    conn = get_conn()
    rows = conn.execute(
        """
        SELECT a.*, p.name AS project_name, p.industry
        FROM visual_assets a
        LEFT JOIN projects p ON p.slug = a.project_slug
        ORDER BY a.updated_at DESC
        LIMIT ?
        """,
        (limit,),
    ).fetchall()
    spec_total = conn.execute("SELECT COUNT(*) FROM visual_specs").fetchone()[0]
    asset_total = conn.execute("SELECT COUNT(*) FROM visual_assets").fetchone()[0]
    conn.close()
    items = []
    for r in rows:
        item = dict(r)
        item["hardware_metrics"] = json.loads(item.pop("hardware_metrics_json") or "{}")
        item["preview_url"] = f"{PREVIEW_ORIGIN}/p/{item['project_slug']}/{item['local_path']}"
        items.append(item)
    return {
        "total_specs_analyzed": spec_total,
        "total_assets": asset_total,
        "items": items,
    }
