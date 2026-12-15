"""HTML 渲染测试"""

from rag_chunk_visualizer.core import chunk_text
from rag_chunk_visualizer.renderer import generate_html


def test_chunk_text_is_html_escaped():
    text = "A <script>alert(1)</script> B"
    chunks = chunk_text(text, chunk_size=100, overlap=10)
    html = generate_html(chunks, 100, 10, len(text))

    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html


def test_chunk_attributes_are_html_escaped():
    text = '"><img src=x onerror=alert(1)>'
    chunks = chunk_text(text, chunk_size=100, overlap=10)
    html = generate_html(chunks, 100, 10, len(text))

    assert "<img src=x" not in html
    assert "&#34;&gt;&lt;img" in html


def test_only_overlap_prefix_is_highlighted():
    text = "0123456789" * 3
    chunks = chunk_text(text, chunk_size=10, overlap=2)
    html = generate_html(chunks, 10, 2, len(text))

    # Chunk wrappers must not carry the overlap class; the striped class belongs
    # only to the prefix span that actually overlaps the previous chunk.
    assert 'class="chunk chunk-1 overlap"' not in html
    assert '<span class="overlap">89</span>01234567' in html
    assert html.count('<span class="overlap">') == len(chunks) - 1
