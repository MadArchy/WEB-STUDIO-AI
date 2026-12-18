import base64
import io

import pytest
from PIL import Image

from content_safety import (
    ContentRejected,
    sanitize_bounded_number,
    sanitize_color,
    sanitize_font_stack,
    sanitize_href,
    sanitize_logo_data_uri,
)
from recommender import combine_scores, cosine_sim


def test_colors_fonts_and_urls():
    assert sanitize_color("#22D3EE") == "#22D3EE"
    with pytest.raises(ContentRejected):
        sanitize_color("#fff;}")
    assert "Inter Tight" not in sanitize_font_stack("Inter, system-ui, sans-serif")
    assert sanitize_font_stack("'Inter Tight', Inter") == "'Inter Tight', Inter"
    with pytest.raises(ContentRejected):
        sanitize_font_stack("Inter; } body{background:url(http://evil)}")
    assert sanitize_href("#contacto") == "#contacto"
    with pytest.raises(ContentRejected):
        sanitize_href("javascript:alert(1)")
    with pytest.raises(ContentRejected):
        sanitize_bounded_number(float("nan"), minimum=0, maximum=10)


def _png_uri() -> str:
    buffer = io.BytesIO()
    Image.new("RGB", (2, 2), (1, 2, 3)).save(buffer, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def test_logo_is_reencoded_and_svg_script_is_rejected():
    safe = sanitize_logo_data_uri(_png_uri())
    assert safe.startswith("data:image/png;base64,")
    payload = base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>').decode()
    with pytest.raises(ContentRejected):
        sanitize_logo_data_uri(f"data:image/svg+xml;base64,{payload}")


def test_recommender_keeps_semantic_score_inside_zero_and_one():
    assert cosine_sim([1.0, 0.0], [1.0, 0.0]) == 1.0
    parts = combine_scores(1.0, 0.55)
    assert parts["semantic"] == 1.0
    assert parts["composite"] > 1
    capped = combine_scores(1.4, 0.2)
    assert capped["semantic"] == 1.0
