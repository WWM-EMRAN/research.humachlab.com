import json
import xml.etree.ElementTree as ET
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PAGES = [
    "index.html",
    "research.html",
    "development.html",
    "projects.html",
    "opportunities.html",
    "publications.html",
    "team.html",
    "news.html",
    "contact.html",
    "member-details.html",
]


class SiteContractTests(unittest.TestCase):
    def test_all_site_json_files_are_valid(self):
        for path in DATA.glob("*.json"):
            with self.subTest(path=path.name):
                json.loads(path.read_text(encoding="utf-8"))

    def test_shared_site_and_page_copy_lives_in_json(self):
        site = json.loads((DATA / "site.json").read_text(encoding="utf-8"))
        self.assertIn("nav", site)
        self.assertIn("hero", site)
        self.assertIn("footer", site)
        for page in PAGES:
            with self.subTest(page=page):
                html = (ROOT / page).read_text(encoding="utf-8")
                self.assertIn('data-humach-page=', html)
                self.assertIn("design-system/humach-research/tokens.css", html)

    def test_public_contact_address_is_consistent(self):
        old_address = "contact@humachresearch.org"
        new_address = "humachresearch@gmail.com"
        site = json.loads((DATA / "site.json").read_text(encoding="utf-8"))
        self.assertEqual(site["brand"]["email"], new_address)
        for path in ROOT.rglob("*"):
            if path.is_file() and path.suffix in {".html", ".json", ".md"}:
                content = path.read_text(encoding="utf-8")
                with self.subTest(path=path.relative_to(ROOT)):
                    self.assertNotIn(old_address, content)

    def test_lab_name_expansion_uses_healthcare_everywhere(self):
        expected = "Human-centered Ubiquitous Machine intelligence for Advanced Computing and Healthcare"
        previous = "Human-centered Ubiquitous Machine intelligence for Advanced Computing and " + "Health"
        site = json.loads((DATA / "site.json").read_text(encoding="utf-8"))
        self.assertEqual(site["brand"]["fullName"], expected)
        text_extensions = {".html", ".json", ".md", ".txt", ".xml"}
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in text_extensions:
                continue
            content = path.read_text(encoding="utf-8")
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotIn(previous + ".", content)
                self.assertNotIn(previous + '"', content)

    def test_each_public_page_has_static_seo_metadata(self):
        for page in PAGES:
            with self.subTest(page=page):
                html = (ROOT / page).read_text(encoding="utf-8")
                self.assertRegex(html, r"<title>[^<]{10,}</title>")
                self.assertRegex(html, r'<meta name="description" content="[^"]{50,}">')
                self.assertIn('rel="canonical"', html)
                self.assertIn('property="og:title"', html)
                self.assertIn('name="twitter:card"', html)
                self.assertIn('application/ld+json', html)

    def test_sitemap_and_robots_cover_main_pages(self):
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        for page in PAGES[:-1]:
            with self.subTest(page=page):
                self.assertIn(f"/{page}", sitemap)
        self.assertIn("Sitemap:", robots)

    def test_new_light_dark_design_system_is_present(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn('html[data-theme="light"]', css)
        self.assertIn('html[data-theme="dark"]', css)
        self.assertIn("--color-primary", css)
        self.assertIn("#ff9c82", css.lower())
        self.assertIn("#8fe2d0", css.lower())
        self.assertNotIn("#d8f05a", css.lower())

    def test_preheader_text_has_contrast_in_both_themes(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn("--color-utility-ink: #ffffff", css)
        self.assertIn("--color-utility-ink: #fff8f5", css)
        self.assertIn(".utility { color: var(--color-utility-ink);", css)

    def test_theme_control_is_available_on_every_active_page(self):
        for page in PAGES:
            with self.subTest(page=page):
                html = (ROOT / page).read_text(encoding="utf-8")
                self.assertIn("humach-theme.js", html)
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn('class="theme-toggle"', renderer)
        theme_script = (ROOT / "assets/js/humach-theme.js").read_text(encoding="utf-8")
        self.assertIn('".theme-toggle"', theme_script)
        self.assertIn('localStorage.setItem("humach-theme", next)', theme_script)

    def test_homepage_keeps_json_content_and_adds_visual_anchor(self):
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn("site.hero", renderer)
        self.assertIn("human-systems.svg", renderer)
        self.assertIn("data-reveal", renderer)

    def test_shared_renderer_uses_local_art_and_json_icons(self):
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn("var heroIllustrations", renderer)
        self.assertIn('class="hero-art-image"', renderer)
        self.assertIn('item.icon || "bi bi-stars"', renderer)
        self.assertIn('icon(item.icon || "bi bi-stars")', renderer)
        for route in ("home", "research", "development", "projects", "opportunities", "publications", "team", "news", "contact"):
            with self.subTest(route=route):
                self.assertIn(f"{route}: ", renderer)
        self.assertIn('heroIllustrations[page] || "human-systems.svg"', renderer)
        self.assertNotIn("site.about.image", renderer)
        self.assertNotIn("assets/img/about.jpg", renderer)

    def test_image_rich_components_have_motion_and_responsive_styles(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn(".hero-art", css)
        self.assertIn(".hero-art-signal path", css)
        self.assertIn(".record-icon", css)
        self.assertIn(".record-card:hover .record-icon", css)
        self.assertIn("#app .record-card, #app .info-card", renderer)
        self.assertIn("@media (max-width: 760px)", css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        self.assertIn("animation-iteration-count: 1", css)

    def test_homepage_sections_use_more_art_and_directory_icons(self):
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn("section-head-art", renderer)
        self.assertIn('"research-mesh.svg"', renderer)
        self.assertIn('"prototype-path.svg"', renderer)
        self.assertIn('icon(group.icon || "bi bi-boxes")', renderer)

    def test_shared_renderer_uses_bootstrap_atlas_layout(self):
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn('class="wrap container-xl"><div class="hero-layout row gx-5 gy-4 align-items-center"', renderer)
        self.assertIn('class="col-lg-7 hero-copy"', renderer)
        self.assertIn('class="hero-art hero-art-col col-lg-5"', renderer)
        self.assertIn('class="card-grid row g-3 ', renderer)
        self.assertIn('three: "col-12 col-md-6 col-xl-4"', renderer)
        self.assertIn('class="section-head row gx-4 align-items-end"', renderer)
        self.assertIn("button.parentElement.nextElementSibling.querySelectorAll", renderer)

    def test_not_found_page_uses_bootstrap_atlas_grid(self):
        page = (ROOT / "404.html").read_text(encoding="utf-8")
        self.assertIn('assets/vendor/bootstrap/css/bootstrap.min.css', page)
        self.assertIn('class="wrap container-xl not-found-inner row gx-5 gy-4 align-items-center"', page)
        self.assertIn('class="col-lg-7"', page)
        self.assertIn('class="not-found-art col-lg-5"', page)

    def test_research_atlas_visual_tokens_and_rules_are_present(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn("--atlas-rule", css)
        self.assertIn(".atlas-kicker", css)
        self.assertIn(".hero-art-col", css)
        self.assertIn(".section-head::before", css)
        self.assertIn(".record-card::before", css)
        self.assertIn("@media (max-width: 991.98px)", css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)

    def test_team_cards_align_profile_headers(self):
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        team_route = renderer.split('} else if (name === "team") {', 1)[1].split('} else if (name === "news") {', 1)[0]
        team_card = renderer.split("var itemCard =", 1)[1].split("var filterTokens =", 1)[0]
        self.assertIn('filterable(data.items, "team-directory", teamItemCard)', team_route)
        self.assertIn('class="team-card-header"', team_card)
        self.assertIn('class="team-card-role"', team_card)
        self.assertIn('alt="Portrait of ', team_card)
        self.assertIn('item.image ? \'<img class="team-card-portrait"', team_card)
        self.assertIn(".team-card-header", css)
        self.assertIn(".team-card-portrait", css)
        self.assertIn("aspect-ratio:", css)

    def test_custom_not_found_page_uses_shared_theme(self):
        page = (ROOT / "404.html").read_text(encoding="utf-8")
        self.assertIn("assets/css/humach-design.css", page)
        self.assertIn("assets/js/humach-theme.js", page)
        self.assertIn("Back to homepage", page)

    def test_motion_has_reduced_motion_path(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        self.assertIn(".reveal-ready [data-reveal]", css)

    def test_local_research_illustrations_are_safe_and_valid(self):
        illustrations = (
            "human-systems.svg",
            "research-mesh.svg",
            "software-build.svg",
            "prototype-path.svg",
            "collaboration.svg",
            "knowledge-flow.svg",
        )
        for name in illustrations:
            path = ROOT / "assets/img/illustrations" / name
            with self.subTest(illustration=name):
                self.assertTrue(path.is_file(), f"Missing illustration: {path}")
                root = ET.parse(path).getroot()
                self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
                self.assertTrue(root.attrib.get("viewBox"))
                for element in root.iter():
                    self.assertNotEqual(element.tag.rsplit("}", 1)[-1].lower(), "script")
                    for key, value in element.attrib.items():
                        if key.rsplit("}", 1)[-1].lower() == "href":
                            self.assertFalse(value and not value.startswith("#"))

    def test_collection_page_copy_has_renderable_sections(self):
        for name in (
            "research",
            "development",
            "projects",
            "opportunities",
            "publications",
            "team",
            "news",
            "contact",
        ):
            with self.subTest(name=name):
                data = json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))
                self.assertTrue(data["hero"]["title"])
                self.assertTrue(data["intro"]["title"])
                self.assertTrue(data["cta"]["title"])

    def test_collection_sizes_match_public_directory_data(self):
        expected = {
            "research": 6,
            "development": 6,
            "projects": 15,
            "opportunities": 5,
            "publications": 21,
            "team": 6,
            "news": 8,
        }
        for name, count in expected.items():
            with self.subTest(name=name):
                data = json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))
                self.assertEqual(len(data["items"]), count)

    def test_member_cv_references_resolve(self):
        cv = json.loads((DATA / "member-cv.json").read_text(encoding="utf-8"))
        projects = json.loads((DATA / "projects.json").read_text(encoding="utf-8"))
        publications = json.loads((DATA / "publications.json").read_text(encoding="utf-8"))
        project_ids = {item["id"] for item in projects["items"]}
        publication_ids = {item["id"] for item in publications["items"]}
        for item in cv["items"]:
            with self.subTest(member=item["memberId"]):
                self.assertTrue(set(item.get("projectIds", [])).issubset(project_ids))
                self.assertTrue(set(item.get("publicationIds", [])).issubset(publication_ids))

    def test_json_local_links_point_to_site_files(self):
        for path in DATA.glob("*.json"):
            payload = json.loads(path.read_text(encoding="utf-8"))
            stack = [payload]
            while stack:
                value = stack.pop()
                if isinstance(value, dict):
                    for key, child in value.items():
                        if key == "url" and isinstance(child, str) and child and not child.startswith(("http:", "https:", "mailto:", "tel:", "#")):
                            target = child.split("#", 1)[0].split("?", 1)[0]
                            if target:
                                with self.subTest(source=path.name, url=child):
                                    self.assertTrue((ROOT / target).exists())
                        stack.append(child)
                elif isinstance(value, list):
                    stack.extend(value)


if __name__ == "__main__":
    unittest.main()
