import datetime
import json
import math
from typing import Any, Dict, List, Optional

import httpx

from db import get_conn, init_db

EMBED_MODEL = "nomic-embed-text:latest"
OLLAMA_URL = "http://127.0.0.1:11434"


def _prompt_to_embed_text(row) -> str:
    techs = ", ".join(json.loads(row["technologies_json"]))
    comps = ", ".join(json.loads(row["visual_components_json"]))
    styles = ", ".join(json.loads(row["style_json"]))
    anims = ", ".join(json.loads(row["animations_json"]))
    return (
        f"{row['name']} | {row['resource_type']} | {row['category']} | "
        f"{row['description']} | Style: {styles} | Components: {comps} | "
        f"Tech: {techs} | Animations: {anims}"
    )[:1000]


def combine_scores(sem_score: float, meta_bonus: float) -> Dict[str, float]:
    """Separa la similitud semántica (0–1) del score compuesto, que puede superar 1."""
    semantic = 0.0 if sem_score < 0 else 1.0 if sem_score > 1 else sem_score
    return {
        "semantic": round(semantic, 4),
        "composite": round((semantic * 0.65) + meta_bonus, 4),
    }


def cosine_sim(a: List[float], b: List[float]) -> float:
    if not a or not b or len(a) != len(b):
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (na * nb)


def ensure_embeddings_indexed(batch_size: int = 32) -> Dict[str, Any]:
    """Generate and persist local Ollama nomic-embed-text vectors for all prompts not yet embedded."""
    init_db()
    conn = get_conn()
    existing_ids = {
        r["prompt_id"]
        for r in conn.execute(
            "SELECT prompt_id FROM prompt_embeddings WHERE model = ?", (EMBED_MODEL,)
        ).fetchall()
    }
    rows = conn.execute("SELECT * FROM prompts WHERE duplicate_of IS NULL").fetchall()
    missing = [r for r in rows if r["id"] not in existing_ids]

    if not missing:
        total = conn.execute("SELECT COUNT(*) FROM prompt_embeddings").fetchone()[0]
        conn.close()
        return {"indexed_now": 0, "total_embeddings": total, "model": EMBED_MODEL}

    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    indexed_now = 0
    with httpx.Client(timeout=60.0) as client:
        for i in range(0, len(missing), batch_size):
            chunk = missing[i : i + batch_size]
            texts = [_prompt_to_embed_text(r) for r in chunk]
            resp = client.post(
                f"{OLLAMA_URL}/api/embed",
                json={"model": EMBED_MODEL, "input": texts},
            )
            resp.raise_for_status()
            vecs = resp.json().get("embeddings", [])
            for row, vec in zip(chunk, vecs):
                conn.execute(
                    """
                    INSERT INTO prompt_embeddings (prompt_id, model, dimensions, vector_json, updated_at)
                    VALUES (?, ?, ?, ?, ?)
                    ON CONFLICT(prompt_id) DO UPDATE SET
                        model=excluded.model,
                        dimensions=excluded.dimensions,
                        vector_json=excluded.vector_json,
                        updated_at=excluded.updated_at
                    """,
                    (row["id"], EMBED_MODEL, len(vec), json.dumps(vec), now),
                )
                indexed_now += 1
            conn.commit()

    total = conn.execute("SELECT COUNT(*) FROM prompt_embeddings").fetchone()[0]
    conn.close()
    return {"indexed_now": indexed_now, "total_embeddings": total, "model": EMBED_MODEL}


def recommend_designs(
    description: str,
    sector: str,
    target_audience: str = "",
    visual_identity: str = "",
    required_features: Optional[List[str]] = None,
    technologies: Optional[List[str]] = None,
    animation_preference: str = "",
    exclude_ids: Optional[List[str]] = None,
    scope: str = "all",
    top_k: int = 5,
) -> Dict[str, Any]:
    """Recommend top designs combining local Ollama embeddings (cosine similarity) + structured metadata scoring."""
    init_db()
    required_features = required_features or []
    technologies = technologies or []
    exclude_set = set(exclude_ids or [])

    query_text = (
        f"Sector: {sector}. Description: {description}. "
        f"Target audience: {target_audience}. Visual identity: {visual_identity}. "
        f"Features: {', '.join(required_features)}. "
        f"Technologies: {', '.join(technologies)}. "
        f"Animations: {animation_preference}."
    )

    query_vec: Optional[List[float]] = None
    used_embeddings = False
    try:
        with httpx.Client(timeout=15.0) as client:
            r = client.post(
                f"{OLLAMA_URL}/api/embed",
                json={"model": EMBED_MODEL, "input": query_text},
            )
            if r.status_code == 200:
                embs = r.json().get("embeddings", [])
                if embs:
                    query_vec = embs[0]
                    used_embeddings = True
    except Exception:
        used_embeddings = False

    conn = get_conn()
    rows = conn.execute(
        """
        SELECT p.*, e.vector_json
        FROM prompts p
        LEFT JOIN prompt_embeddings e ON e.prompt_id = p.id
        WHERE p.duplicate_of IS NULL
        """
    ).fetchall()
    conn.close()

    sector_tokens = {t.lower() for t in sector.replace("&", " ").split() if len(t) > 2}
    vis_tokens = {t.lower() for t in visual_identity.split() if len(t) > 2}
    anim_tokens = {t.lower() for t in animation_preference.split() if len(t) > 2}
    feat_low = [f.lower() for f in required_features]
    tech_low = [t.lower() for t in technologies]

    scored = []
    for row in rows:
        if row["id"] in exclude_set:
            continue

        rtype = row["resource_type"]
        if scope == "pages" and rtype in ("Componente UI", "Hero section", "Tutorial"):
            continue
        if scope == "components" and rtype not in ("Componente UI", "Hero section"):
            continue

        sem_score = 0.0
        if query_vec and row["vector_json"]:
            sem_score = cosine_sim(query_vec, json.loads(row["vector_json"]))

        cat_low = row["category"].lower()
        style_list = json.loads(row["style_json"])
        tech_list = json.loads(row["technologies_json"])
        comp_list = json.loads(row["visual_components_json"])
        anim_list = json.loads(row["animations_json"])

        reasons = []
        meta_bonus = 0.0

        if any(t in cat_low for t in sector_tokens):
            meta_bonus += 0.14
            reasons.append(f"Coincide directamente con el sector '{row['category']}'")

        matched_techs = [t for t in tech_list if any(tl in t.lower() for tl in tech_low)]
        if matched_techs:
            meta_bonus += min(0.10, 0.04 * len(matched_techs))
            reasons.append(f"Stack compatible: {', '.join(matched_techs[:2])}")

        matched_comps = [c for c in comp_list if any(fl in c.lower() for fl in feat_low)]
        if matched_comps:
            meta_bonus += min(0.10, 0.04 * len(matched_comps))
            reasons.append(f"Incluye componentes clave: {', '.join(matched_comps[:2])}")

        if any(vt in " ".join(style_list).lower() for vt in vis_tokens):
            meta_bonus += 0.07
            reasons.append(f"Identidad visual afín ({', '.join(style_list[:2])})")

        if any(at in " ".join(anim_list).lower() for at in anim_tokens):
            meta_bonus += 0.06
            reasons.append(f"Animación alineada ({anim_list[0]})")

        if row["generation_status"] == "generated":
            meta_bonus += 0.08
            reasons.append("Demo ejecutable disponible para vista previa inmediata")

        if sem_score > 0:
            reasons.insert(0, f"Similitud semántica {round(sem_score * 100)}% ({EMBED_MODEL})")

        if not reasons:
            reasons.append(f"Arquitectura {row['resource_type']} versátil en {row['category']}")

        scored_parts = combine_scores(sem_score, meta_bonus)
        total_score = scored_parts["composite"]
        semantic_score = scored_parts["semantic"]

        # Suggested traits to adopt from this reference
        suggested_traits = ["overall_style", "layout"]
        if row["resource_type"] in ("Hero section", "Landing page"):
            suggested_traits.append("cover")
        if matched_comps:
            suggested_traits.append("navigation")
        if anim_list:
            suggested_traits.append("animations")

        # Extract the 10 Phase 03 useful features present in this reference
        extracted_features = {
            "navbar": any("navbar" in c.lower() for c in comp_list),
            "hero": any("hero" in c.lower() for c in comp_list) or rtype == "Hero section",
            "colors": json.loads(row["colors_json"])[:4],
            "typography": json.loads(row["typography_json"])[:2],
            "animations": anim_list[:2],
            "galleries": any(k in " ".join(comp_list).lower() for k in ("carousel", "bento", "3d")),
            "forms": any("form" in c.lower() for c in comp_list),
            "dashboards": rtype == "Dashboard" or any("dashboard" in c.lower() for c in comp_list),
            "layout": rtype,
            "interactive_effects": anim_list[:2] or ["CSS Transitions"],
        }

        scored.append(
            {
                "prompt": {
                    "id": row["id"],
                    "name": row["name"],
                    "collection": row["collection"],
                    "category": row["category"],
                    "resource_type": row["resource_type"],
                    "description": row["description"],
                    "technologies": tech_list,
                    "visual_components": comp_list,
                    "colors": json.loads(row["colors_json"]),
                    "typography": json.loads(row["typography_json"]),
                    "style": style_list,
                    "animations": anim_list,
                    "generation_status": row["generation_status"],
                    "preview_slug": row["preview_slug"],
                    "thumbnail_url": row["thumbnail_url"],
                },
                "score": total_score,
                "semantic_similarity": semantic_score,
                "justification": " · ".join(reasons[:3]),
                "suggested_traits": list(dict.fromkeys(suggested_traits)),
                "extracted_features": extracted_features,
            }
        )

    scored.sort(key=lambda x: x["score"], reverse=True)
    return {
        "used_embeddings": used_embeddings,
        "embedding_model": EMBED_MODEL if used_embeddings else "metadata_fallback",
        "recommendations": scored[:top_k],
        "alternatives": scored[top_k : top_k + 10],
    }
