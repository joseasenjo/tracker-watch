from pathlib import Path

from traceguard.site import build_site

RUNS = Path(__file__).resolve().parent.parent / "data" / "runs"


def test_policy_title_headings_and_sitemap(tmp_path):
    out = tmp_path / "site"
    build_site(RUNS, out, base_url="https://example.org/tw/")
    home = (out / "index.html").read_text(encoding="utf-8")
    assert "Content-Security-Policy" in home and "<title>Tracker Watch · Tracker Watch</title>" not in home
    assert "api.github.com" in (out / "request.html").read_text(encoding="utf-8")
    for page in ("protect.html", "extension-privacy.html"):
        assert (out / page).read_text(encoding="utf-8").count("<h1>") == 1
    sitemap = (out / "sitemap.xml").read_text(encoding="utf-8")
    assert "<loc>https://example.org/tw/</loc>" in sitemap and "/go/" not in sitemap
