import json
import os
import re
import shutil
import struct
import subprocess
from datetime import datetime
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

    def test_active_copy_has_no_mojibake(self):
        site = json.loads((DATA / "site.json").read_text(encoding="utf-8"))
        self.assertEqual(site["utilityBar"]["text"], "Research · Development · Training · Collaboration")
        self.assertIn("That page isn’t here.", (ROOT / "404.html").read_text(encoding="utf-8"))
        self.assertIn("© HUMACH Research", (ROOT / "404.html").read_text(encoding="utf-8"))
        active_sources = list(DATA.glob("*.json")) + [ROOT / page for page in PAGES + ["404.html"]]
        for path in active_sources:
            content = path.read_text(encoding="utf-8")
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotIn("Â", content)
                self.assertNotIn("â€™", content)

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

    def test_all_pages_have_the_branded_accessible_loading_screen(self):
        for page in PAGES:
            with self.subTest(page=page):
                html = (ROOT / page).read_text(encoding="utf-8")
                self.assertIn('class="loading-screen"', html)
                self.assertIn('role="status"', html)
                self.assertIn('aria-label="Loading page content"', html)
                self.assertIn('class="loading-indicator"', html)
                self.assertIn('class="loading-skeleton"', html)
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn(".loading-indicator", css)
        self.assertIn("@keyframes loading-pulse", css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn('root.setAttribute("aria-busy", "false")', renderer)
        self.assertEqual(self.run_renderer("home")["ariaBusy"], "false")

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
        self.assertEqual(site["seo"]["title"], "HUMACH Research | Human-Centered AI, Computing & Healthcare")
        self.assertEqual(site["about"]["acronym"][-1], {"letter": "H", "word": "Healthcare"})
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
        self.assertIn("--color-primary: #17191c", css.lower())
        self.assertIn("--color-primary-strong: #fff", css.lower())
        self.assertNotIn("#d8f05a", css.lower())

    def test_preheader_text_has_contrast_in_both_themes(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertEqual(2, css.count("--color-utility-ink: #fff"))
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
        self.assertIn("data.image", renderer)
        self.assertEqual("assets/img/cinematic/research-people.svg", json.loads((DATA / "site.json").read_text(encoding="utf-8"))["hero"]["image"])
        self.assertIn("data-reveal", renderer)

    def test_shared_renderer_uses_local_art_and_json_icons(self):
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn('class="hero-art-image"', renderer)
        self.assertIn('item.icon || "bi bi-stars"', renderer)
        self.assertIn('icon(item.icon || "bi bi-stars")', renderer)
        self.assertIn("data.image ? ", renderer)
        self.assertIn("assets/img/cinematic/", renderer)
        self.assertIn("site.about.image", renderer)
        self.assertNotIn("assets/img/about.jpg", renderer)

    def test_image_rich_components_have_motion_and_responsive_styles(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn(".hero-art", css)
        art = (ROOT / "assets/img/cinematic/research-people.svg").read_text(encoding="utf-8")
        self.assertIn("Research collaboration and student learning", art)
        self.assertIn(".record-icon", css)
        self.assertIn(".record-card:hover .record-icon", css)
        self.assertIn("#app .record-card, #app .info-card", renderer)
        self.assertIn("@media (max-width: 760px)", css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        self.assertIn("animation: none !important", css)

    def test_homepage_sections_use_more_art_and_directory_icons(self):
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn("section-head-art", renderer)
        self.assertIn('"assets/img/cinematic/research-health-ai.svg"', renderer)
        self.assertIn('"assets/img/cinematic/software-lab.svg"', renderer)
        self.assertIn('"assets/img/cinematic/scholarly-work.svg"', renderer)
        self.assertIn('icon(group.icon || "bi bi-boxes")', renderer)

    def test_shared_renderer_uses_bootstrap_atlas_layout(self):
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn('class="wrap hero-layout"', renderer)
        self.assertIn('class="hero-copy"', renderer)
        self.assertIn('class="hero-art"', renderer)
        self.assertIn('class="card-grid card-grid-', renderer)
        self.assertIn('class="section-head', renderer)
        self.assertIn("button.parentElement.nextElementSibling.querySelectorAll", renderer)

    def test_active_pages_have_no_remote_runtime_dependencies(self):
        pages = PAGES + ["404.html"]
        runtime_tag = re.compile(r"<(?:script|link)\b[^>]*>", re.IGNORECASE)
        url_attr = re.compile(r'\b(?:src|href)="([^"]+)"', re.IGNORECASE)
        for page in pages:
            html = (ROOT / page).read_text(encoding="utf-8")
            for tag in runtime_tag.findall(html):
                is_script = tag.lower().startswith("<script") and "src=" in tag.lower()
                is_stylesheet = tag.lower().startswith("<link") and 'rel="stylesheet"' in tag.lower()
                if is_script or is_stylesheet:
                    match = url_attr.search(tag)
                    self.assertIsNotNone(match, f"Runtime URL missing in {page}: {tag}")
                    self.assertFalse(match.group(1).startswith(("http:", "https:", "//")), f"Remote runtime URL in {page}: {match.group(1)}")
            self.assertNotIn("assets/vendor/bootstrap/", html, page)
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertNotRegex(css, r"@import\s+url\(\s*['\"]?https?://")

    def test_shared_renderer_uses_inline_svg_icons(self):
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn('var icon = function (value)', renderer)
        self.assertIn('<svg class="icon ', renderer)
        self.assertNotIn("'<i class=\"' + esc(value", renderer)

    def test_rendered_home_has_local_decorative_matrix_layers(self):
        rendered = self.run_renderer("home")["app"]
        self.assertIn('class="matrix-pattern matrix-hero"', rendered)
        self.assertIn('class="matrix-pattern matrix-card"', rendered)
        self.assertIn('aria-hidden="true"', rendered)

    def test_first_card_in_each_record_grid_omits_its_image(self):
        research = json.loads((DATA / "research.json").read_text(encoding="utf-8"))
        research["items"][0]["image"] = "assets/img/cinematic/research-health-ai.svg"
        research["items"][1]["image"] = "assets/img/cinematic/research-people.svg"
        rendered = self.run_renderer("research", updates={"research": research})["app"]
        cards = re.findall(r'<article class="record-card".*?</article>', rendered, re.DOTALL)
        self.assertGreaterEqual(len(cards), 2)
        self.assertNotIn('class="record-image"', cards[0])
        self.assertIn('class="record-image"', cards[1])

    def test_first_team_card_keeps_its_portrait(self):
        team = json.loads((DATA / "team.json").read_text(encoding="utf-8"))
        team["items"][0]["image"] = "assets/img/emran.jpg"
        rendered = self.run_renderer("team", updates={"team": team})["app"]
        first_card = rendered.split('<article class="record-card team-card"', 1)[1].split("</article>", 1)[0]
        self.assertIn('class="team-card-portrait" src="assets/img/emran.jpg"', first_card)

    def test_homepage_team_preview_keeps_first_member_portrait(self):
        rendered = self.run_renderer("home")["app"]
        team_section = rendered.split("<h2>People Behind HUMACH</h2>", 1)[1].split(
            '<a class="text-link" href="team.html">', 1
        )[0]
        first_card = team_section.split('<div class="card-grid card-grid-three">', 1)[1].split(
            "</article>", 1
        )[0]
        self.assertIn('<img class="team-card-portrait" src="assets/img/emran.jpg"', first_card)

    def test_list_rows_have_full_hover_and_keyboard_focus_treatment(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertRegex(css, r"\.step-list li:hover,\s*\.step-list li:focus-within")
        self.assertRegex(css, r"\.publication-list article:hover,\s*\.publication-list article:focus-within")
        self.assertGreaterEqual(css.count("background: var(--color-primary-strong);"), 2)

    def test_matrix_cards_are_bottom_right_and_animate_visibly(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertRegex(css, r"\.matrix-card\s*\{[^}]*right:\s*10px;[^}]*bottom:\s*10px;")
        self.assertIn(".matrix-dot.is-signal { opacity: .8; --dot-opacity: .8; }", css)
        self.assertIn(".record-card:hover .matrix-card .matrix-dot", css)
        self.assertIn("@keyframes matrix-fall", css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        self.assertRegex(self.run_renderer("home")["app"], r'class="matrix-dot is-signal" style="--dot-opacity:0\.8;')

    def test_shared_header_has_accessible_scroll_to_top_control_and_arrow_treatment(self):
        rendered = self.run_renderer("home")
        self.assertIn('data-scroll-top aria-label="Back to top"', rendered["header"])
        self.assertIn('class="scroll-top"', rendered["header"])
        self.assertNotIn('class="button button-1"', rendered["header"])
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn('document.querySelector("[data-scroll-top]")', renderer)
        self.assertIn("scrollTop.hidden = window.scrollY < 320", renderer)
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn(".button::after", css)
        self.assertIn(".button:hover::after", css)
        self.assertIn("border-radius: 50%", css)

    def test_cv_sections_are_independently_numbered_ordered_lists(self):
        rendered = self.run_renderer("member-details")["app"]
        for title in ("Academic background", "Professional experience", "Awards and achievements",
                      "Certificates and courses", "Projects", "Publications"):
            with self.subTest(section=title):
                block = rendered.split(f'<section class="cv-section"><h2>{title}</h2>', 1)[1].split("</section>", 1)[0]
                self.assertIn('<ol class="cv-list">', block)
                self.assertRegex(block, r"<li><article><h3>")
                self.assertGreater(block.count("<li>"), 1)

    def test_team_details_and_nested_buttons_have_theme_safe_hover_focus_colors(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn(".team-card details", css)
        self.assertIn(".team-card:hover details", css)
        self.assertIn(".team-card:focus-within details", css)
        self.assertRegex(css, r"\.team-card:hover \.record-links \.button,\s*\.team-card:focus-within \.record-links \.button")
        self.assertIn("color: var(--color-foreground); background: var(--color-surface);", css)
        self.assertIn("border-radius: 999px;", css)

    def test_native_layout_has_narrow_viewport_rules(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn(".hero-layout { display: grid;", css)
        self.assertRegex(css, r"@media\s*\(max-width:\s*760px\)")
        self.assertIn(".card-grid", css)
        self.assertNotIn("--bs-gutter-x", css)
        self.assertIn("font-size: .7rem; line-height: 1.3;", css)
        self.assertIn(".info-card {", css)
        self.assertIn("border: 1px solid var(--atlas-rule);", css)

    def run_renderer(self, page, failed_fetch=None, updates=None):
        node = shutil.which("node")
        if not node:
            self.skipTest("Node.js is required for renderer behavior checks")
        data = {
            path.stem: json.loads(path.read_text(encoding="utf-8"))
            for path in DATA.glob("*.json")
        }
        for name, value in (updates or {}).items():
            data[name] = value
        script = r"""
const fs = require("fs");
const datasets = JSON.parse(process.env.HUMACH_TEST_DATA);
const failedFetch = process.env.HUMACH_TEST_FAILED_FETCH;
const app = { innerHTML: "", attributes: {}, setAttribute(name, value) { this.attributes[name] = value; } };
app.querySelector = () => null;
const elements = {
  "#app": app,
  "#shell-header": { innerHTML: "" },
  "#shell-footer": { innerHTML: "" },
  'meta[name="keywords"]': { content: "" },
  'meta[name="theme-color"]': { content: "" },
  'meta[property="og:title"]': { content: "" }
};
global.document = {
  body: { dataset: { humachPage: process.env.HUMACH_TEST_PAGE } },
  title: "",
  documentElement: { classList: { add() {} } },
  addEventListener(name, callback) {
    if (name === "DOMContentLoaded") this.ready = callback;
  },
  querySelector(selector) { return elements[selector] || null; },
  querySelectorAll() { return []; }
};
global.window = { matchMedia: () => ({ matches: true }), addEventListener() {}, requestAnimationFrame(callback) { callback(); }, innerHeight: 800, scrollY: 0 };
global.location = { hash: "#emran-ali", search: "", reload() {} };
global.fetch = (url) => {
  const name = url.match(/data\/([^/.]+)\.json$/)[1];
  if (name === failedFetch) return Promise.reject(new Error("test fetch failure"));
  return Promise.resolve({ ok: true, json: () => Promise.resolve(datasets[name]) });
};
console.error = () => {};
eval(fs.readFileSync("assets/js/humach-site.js", "utf8"));
document.ready();
setImmediate(() => process.stdout.write(JSON.stringify({
  app: app.innerHTML,
  ariaBusy: app.attributes["aria-busy"],
  header: elements["#shell-header"].innerHTML,
  footer: elements["#shell-footer"].innerHTML
})));
"""
        result = subprocess.run(
            [node, "-e", script],
            cwd=ROOT,
            env={
                **os.environ,
                "HUMACH_TEST_DATA": json.dumps(data),
                "HUMACH_TEST_PAGE": page,
                "HUMACH_TEST_FAILED_FETCH": failed_fetch or "",
            },
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        return json.loads(result.stdout)

    def test_json_loader_keeps_error_state_after_fetch_failure(self):
        rendered = self.run_renderer("research", failed_fetch="research")["app"]
        self.assertIn("<h1>Content is temporarily unavailable</h1>", rendered)
        self.assertIn("test fetch failure", rendered)
        self.assertIn(">Try again</button>", rendered)

    def test_json_visual_assets_resolve_to_local_files(self):
        datasets = ("site", "research", "development", "projects", "opportunities", "publications", "team", "news", "contact")
        for name in datasets:
            with self.subTest(dataset=name):
                data = json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))
                hero = data.get("hero", {})
                image = hero.get("image")
                self.assertTrue(image, f"{name}.json hero is missing its local image")
                self.assertFalse(image.startswith(("http:", "https:", "//")))
                self.assertTrue((ROOT / image).is_file(), f"Missing image: {image}")
                self.assertTrue(hero.get("imageAlt"), f"{name}.json hero is missing imageAlt")
                records = data.get("items", data.get("members", []))
                for record in records:
                    if record.get("image"):
                        self.assertFalse(record["image"].startswith(("http:", "https:", "//")))
                        self.assertTrue((ROOT / record["image"]).is_file(), f"Missing image: {record['image']}")
                        self.assertTrue(record.get("imageAlt"), f"{name}.json image missing imageAlt: {record.get('id')}")

    def test_optional_card_images_have_alt_text_and_local_urls(self):
        data = json.loads((DATA / "research.json").read_text(encoding="utf-8"))
        data["items"][0].pop("image", None)
        rendered = self.run_renderer("research", updates={"research": data})["app"]
        first_card = rendered.split("<article class=\"record-card\"", 1)[1].split("</article>", 1)[0]
        self.assertNotIn('class="record-image"', first_card)

    def test_renderer_uses_intended_copyright_and_cv_separator(self):
        rendered = self.run_renderer("member-details")
        self.assertIn("\u00a9 " + str(datetime.now().year), rendered["footer"])
        self.assertIn("Emran Ali", rendered["app"])
        self.assertIn("\u00b7", rendered["app"])
        self.assertNotIn("\u00c2\u00a9", rendered["footer"])
        self.assertNotIn("\u00c2\u00b7", rendered["app"])

    def test_home_hero_uses_local_subject_relevant_scene(self):
        relative = "assets/img/cinematic/research-people.svg"
        path = ROOT / relative
        self.assertTrue(path.is_file(), f"Missing home hero artwork: {relative}")
        root = ET.parse(path).getroot()
        source = path.read_text(encoding="utf-8")
        self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertIn("Students and researchers gather around a laptop", source)
        self.assertNotRegex(source, r"(?:href|src)\s*=\s*['\"]https?://")
        for element in root.iter():
            self.assertNotEqual(element.tag.rsplit("}", 1)[-1].lower(), "script")
        site = json.loads((DATA / "site.json").read_text(encoding="utf-8"))
        self.assertEqual(site["hero"]["image"], relative)
        self.assertIn("collaborating", site["hero"]["imageAlt"])

    def test_selected_theme_uses_quantumlab_monochrome_tokens(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        light = css.split('html[data-theme="light"] {', 1)[1].split("}", 1)[0]
        dark = css.split('html[data-theme="dark"] {', 1)[1].split("}", 1)[0]
        self.assertIn("--color-background: #ffffff", light)
        self.assertIn("--color-foreground: #17191c", light)
        self.assertIn("--color-background: #17191c", dark)
        self.assertIn("--color-foreground: #fff", dark)

    def test_quantumlab_v5_theme_is_shared_and_matrix_decor_is_present(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8").lower()
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn("--color-background: #ffffff", css)
        self.assertIn("--color-foreground: #17191c", css)
        self.assertIn("border-radius: 0", css)
        self.assertIn(".utility .button", css)
        self.assertIn(".matrix-pattern", css)
        self.assertIn("filter: grayscale(1)", css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        self.assertIn('class="matrix-pattern', renderer)
        self.assertIn("data-matrix", renderer)

    def test_v5_neutral_tokens_are_available_in_both_themes(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8").lower()
        light = css.split('html[data-theme="light"] {', 1)[1].split("}", 1)[0]
        dark = css.split('html[data-theme="dark"] {', 1)[1].split("}", 1)[0]
        for theme in (light, dark):
            with self.subTest(theme="light" if theme is light else "dark"):
                self.assertIn("--color-primary:", theme)
                self.assertIn("--color-border:", theme)
        self.assertIn("--color-primary: #17191c", light)
        self.assertIn("--color-background: #ffffff", light)
        self.assertIn("--color-background: #17191c", dark)
        self.assertIn("--color-surface-raised:", dark)
        self.assertIn("--radius-card: 0", css)

    def test_primary_pages_share_the_v5_visual_system(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        site = json.loads((DATA / "site.json").read_text(encoding="utf-8"))
        self.assertEqual("#ffffff", site["seo"]["themeColor"].lower())
        for page in PAGES + ["404.html"]:
            with self.subTest(page=page):
                html = (ROOT / page).read_text(encoding="utf-8")
                self.assertIn('href="assets/css/humach-design.css"', html)
                self.assertIn('name="theme-color" content="#ffffff"', html.lower())

    def test_unset_theme_defaults_to_v5_light_palette(self):
        theme = (ROOT / "assets/js/humach-theme.js").read_text(encoding="utf-8")
        self.assertIn('var theme = "light";', theme)
        self.assertIn('if (saved === "dark" || saved === "light") theme = saved;', theme)

    def test_hero_relies_on_particle_art_instead_of_generic_orbit_overlay(self):
        rendered = self.run_renderer("home")["app"]
        self.assertNotIn("hero-art-orbit", rendered)
        self.assertNotIn("hero-art-signal", rendered)

    def test_matrix_motion_has_reduced_motion_fallback(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        renderer = (ROOT / "assets/js/humach-site.js").read_text(encoding="utf-8")
        self.assertIn(".matrix-pattern", css)
        self.assertIn("@keyframes matrix-fall", css)
        self.assertIn(".matrix-pattern.is-animating .matrix-dot", css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        reduced = css.split("@media (prefers-reduced-motion: reduce)", 1)[1].split("@media print", 1)[0]
        self.assertIn("animation: none", reduced)
        self.assertIn("opacity: 1", reduced)
        self.assertIn('entry.target.classList.add("is-animating")', renderer)
        self.assertIn("if (!window.matchMedia(\"(prefers-reduced-motion: reduce)\").matches && \"IntersectionObserver\" in window)", renderer)

    def test_v5_image_hover_keeps_overlays_legible(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn("filter: grayscale(1)", css)
        self.assertIn(".hero-art:hover .hero-art-image", css)
        self.assertIn(".record-card:hover", css)
        self.assertIn("background: var(--color-primary-strong)", css)

    def test_not_found_page_uses_bootstrap_atlas_grid(self):
        page = (ROOT / "404.html").read_text(encoding="utf-8")
        self.assertNotIn("assets/vendor/bootstrap/css/bootstrap.min.css", page)
        self.assertIn('class="wrap not-found-inner"', page)
        self.assertIn('class="not-found-copy"', page)
        self.assertIn('class="not-found-art"', page)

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
        self.assertIn('item.imageAlt || ("Portrait of " + name)', team_card)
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

    def test_cinematic_assets_exist_and_are_safe_svg(self):
        paths = (
            "assets/img/cinematic/humach-signal-galaxy.svg",
            "assets/img/cinematic/research-health-ai.svg",
            "assets/img/cinematic/software-lab.svg",
            "assets/img/cinematic/prototype-workbench.svg",
            "assets/img/cinematic/scholarly-work.svg",
            "assets/img/cinematic/research-people.svg",
            "assets/img/cinematic/research-seminar.svg",
        )
        for relative_path in paths:
            path = ROOT / relative_path
            with self.subTest(path=relative_path):
                self.assertTrue(path.is_file())
                svg = ET.parse(path).getroot()
                self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
                for element in svg.iter():
                    self.assertNotEqual(element.tag.rsplit("}", 1)[-1].lower(), "script")
                    for key, value in element.attrib.items():
                        if key.rsplit("}", 1)[-1].lower() in {"href", "src"}:
                            self.assertFalse(value.startswith(("http:", "https:", "data:")))

    def test_collection_heroes_use_subject_matched_local_visuals(self):
        expected = {
            "research": "research-health-ai.svg",
            "development": "software-lab.svg",
            "projects": "prototype-workbench.svg",
            "publications": "scholarly-work.svg",
            "opportunities": "research-people.svg",
            "team": "research-people.svg",
            "news": "research-seminar.svg",
            "contact": "research-people.svg",
        }
        for page, filename in expected.items():
            with self.subTest(page=page):
                hero = json.loads((DATA / f"{page}.json").read_text(encoding="utf-8"))["hero"]
                self.assertEqual(f"assets/img/cinematic/{filename}", hero["image"])
                self.assertTrue((ROOT / hero["image"]).is_file())
                self.assertTrue(hero.get("imageAlt"))

    def test_logo_concepts_reference_the_selected_live_brand_asset(self):
        page = ROOT / "brand-concepts.html"
        self.assertTrue(page.is_file())
        markup = page.read_text(encoding="utf-8")
        for letter in (
            "g-sleep-atlas",
            "h-signal-to-insight",
            "i-open-study",
            "j-human-first",
            "k-insight-loom",
        ):
            path = ROOT / f"assets/img/brand/concepts/logo-option-{letter}.svg"
            self.assertTrue(path.is_file())
            self.assertIn(path.name, markup)
            self.assertEqual("{http://www.w3.org/2000/svg}svg", ET.parse(path).getroot().tag)
        for concept in ("Sleep Atlas", "Signal to Insight", "Open Study", "Human First", "Insight Loom"):
            self.assertIn(concept, markup)
        site = json.loads((DATA / "site.json").read_text(encoding="utf-8"))
        self.assertEqual("assets/img/brand/humach-learning-chip.svg", site["brand"]["logo"])

    def test_selected_learning_chip_brand_assets_are_live_and_exported(self):
        site = json.loads((DATA / "site.json").read_text(encoding="utf-8"))
        brand = site["brand"]
        self.assertEqual("assets/img/brand/humach-learning-chip.svg", brand["logo"])
        self.assertEqual("assets/img/brand/humach-learning-chip.svg", brand["footerLogo"])
        mark = ROOT / brand["logo"]
        self.assertTrue(mark.is_file())
        root = ET.parse(mark).getroot()
        self.assertEqual("{http://www.w3.org/2000/svg}svg", root.tag)
        self.assertFalse(any(element.tag.rsplit("}", 1)[-1].lower() == "text" for element in root.iter()))
        expected_sizes = {
            "humach-logo-square-16.png": (16, 16),
            "humach-logo-square-32.png": (32, 32),
            "humach-logo-square-48.png": (48, 48),
            "humach-logo-square-64.png": (64, 64),
            "humach-logo-square-128.png": (128, 128),
            "humach-logo-square-180.png": (180, 180),
            "humach-logo-square-256.png": (256, 256),
            "humach-logo-square.png": (512, 512),
            "humach-logo-square-transparent.png": (512, 512),
            "humach-favicon-32.png": (32, 32),
            "humach-favicon-64.png": (64, 64),
            "humach-apple-touch-icon.png": (180, 180),
            "humach-logo-footer.png": (420, 142),
        }
        for filename, dimensions in expected_sizes.items():
            path = ROOT / "assets/img/brand" / filename
            self.assertTrue(path.is_file(), filename)
            self.assertEqual(b"\x89PNG\r\n\x1a\n", path.read_bytes()[:8], filename)
            self.assertEqual(dimensions, struct.unpack(">II", path.read_bytes()[16:24]), filename)

    def test_confluence_logo_concept_has_light_dark_and_lockup_assets(self):
        page = ROOT / "logo-confluence-concept.html"
        self.assertTrue(page.is_file())
        markup = page.read_text(encoding="utf-8")
        for filename in (
            "humach-confluence-mark.svg",
            "humach-confluence-mark-light.svg",
            "humach-confluence-lockup.svg",
        ):
            path = ROOT / "assets/img/brand/concepts" / filename
            self.assertTrue(path.is_file())
            self.assertIn(filename, markup)
            root = ET.parse(path).getroot()
            self.assertEqual("{http://www.w3.org/2000/svg}svg", root.tag)
            for element in root.iter():
                self.assertNotEqual(element.tag.rsplit("}", 1)[-1].lower(), "script")

    def test_researcher_logo_concept_uses_recognizable_lab_imagery(self):
        page = ROOT / "logo-researcher-concept.html"
        mark = ROOT / "assets/img/brand/concepts/humach-researcher-lens-mark.svg"
        self.assertTrue(page.is_file())
        self.assertTrue(mark.is_file())
        markup = page.read_text(encoding="utf-8")
        svg = ET.parse(mark).getroot()
        self.assertIn("humach-researcher-lens-mark.svg", markup)
        self.assertIn("RESEARCH LAB", markup)
        self.assertEqual("{http://www.w3.org/2000/svg}svg", svg.tag)
        self.assertIn("health signal traveling from the screen", " ".join(svg.itertext()).lower())

    def test_wordmark_logo_concept_is_readable_and_has_light_dark_versions(self):
        page = ROOT / "logo-wordmark-concept.html"
        self.assertTrue(page.is_file())
        markup = page.read_text(encoding="utf-8")
        self.assertIn("The name is the logo.", markup)
        for filename in ("humach-wordmark.svg", "humach-wordmark-inverse.svg"):
            path = ROOT / "assets/img/brand/concepts" / filename
            self.assertTrue(path.is_file())
            self.assertIn(filename, markup)
            self.assertEqual("{http://www.w3.org/2000/svg}svg", ET.parse(path).getroot().tag)

    def test_pictorial_logo_concept_contains_no_lettering(self):
        page = ROOT / "logo-pictorial-concept.html"
        mark = ROOT / "assets/img/brand/concepts/humach-open-study-emblem.svg"
        self.assertTrue(page.is_file())
        self.assertTrue(mark.is_file())
        markup = page.read_text(encoding="utf-8")
        root = ET.parse(mark).getroot()
        self.assertIn("Pure pictorial mark", markup)
        self.assertEqual("{http://www.w3.org/2000/svg}svg", root.tag)
        self.assertFalse(any(element.tag.rsplit("}", 1)[-1].lower() == "text" for element in root.iter()))
        self.assertIn("open book", " ".join(root.itertext()).lower())

    def test_research_canopy_logo_is_image_only_and_previewable(self):
        page = ROOT / "logo-research-canopy.html"
        mark = ROOT / "assets/img/brand/concepts/humach-research-canopy.svg"
        self.assertTrue(page.is_file())
        self.assertTrue(mark.is_file())
        markup = page.read_text(encoding="utf-8")
        root = ET.parse(mark).getroot()
        self.assertIn("Many fields. One living research ecosystem.", markup)
        self.assertEqual("{http://www.w3.org/2000/svg}svg", root.tag)
        self.assertFalse(any(element.tag.rsplit("}", 1)[-1].lower() == "text" for element in root.iter()))
        self.assertIn("six branches", " ".join(root.itertext()).lower())

    def test_neural_brain_logo_variations_are_image_only_and_previewed(self):
        page = ROOT / "logo-neural-brain-variations.html"
        self.assertTrue(page.is_file())
        markup = page.read_text(encoding="utf-8")
        self.assertEqual(9, markup.count('class="option"'))
        self.assertEqual(9, markup.count('class="dark-option"'))
        for name in (
            "humach-ai-human-node.svg",
            "humach-ai-multimodal.svg",
            "humach-ai-wearable.svg",
            "humach-ai-sleep-wave.svg",
            "humach-ai-language-agent.svg",
            "humach-ai-research-code.svg",
            "humach-ai-learning.svg",
            "humach-ai-collaboration.svg",
            "humach-ai-society.svg",
        ):
            mark = ROOT / "assets/img/brand/concepts" / name
            self.assertTrue(mark.is_file())
            self.assertIn(name, markup)
            root = ET.parse(mark).getroot()
            self.assertEqual("{http://www.w3.org/2000/svg}svg", root.tag)
            self.assertFalse(any(element.tag.rsplit("}", 1)[-1].lower() == "text" for element in root.iter()))

    def test_neural_brain_variations_connect_to_humach_research_themes(self):
        page = ROOT / "logo-neural-brain-variations.html"
        markup = page.read_text(encoding="utf-8")
        themes = (
            "Human-centered AI",
            "Multimodal AI",
            "Biomedical & sleep health",
            "NLP & generative agents",
            "Software engineering",
            "AI education & training",
        )
        for theme in themes:
            self.assertIn(theme, markup)
        for name, subject in {
            "humach-ai-human-node.svg": "human-centered focus",
            "humach-ai-multimodal.svg": "signals, images, language, and graph data",
            "humach-ai-wearable.svg": "wearable health sensors",
            "humach-ai-sleep-wave.svg": "sleep-health signals",
            "humach-ai-language-agent.svg": "language, generative AI, agents",
            "humach-ai-research-code.svg": "research software and automation",
            "humach-ai-learning.svg": "AI tutoring and student research training",
            "humach-ai-collaboration.svg": "collaborative interdisciplinary research",
            "humach-ai-society.svg": "ubiquitous human-centered systems",
        }.items():
            mark = ROOT / "assets/img/brand/concepts" / name
            self.assertTrue(mark.is_file())
            self.assertIn(name, markup)
            root = ET.parse(mark).getroot()
            self.assertEqual("{http://www.w3.org/2000/svg}svg", root.tag)
            self.assertIn(subject.lower(), " ".join(root.itertext()).lower())
            self.assertFalse(any(element.tag.rsplit("}", 1)[-1].lower() == "text" for element in root.iter()))

    def test_neural_brain_gallery_has_dark_and_small_size_previews(self):
        page = ROOT / "logo-neural-brain-variations.html"
        markup = page.read_text(encoding="utf-8")
        self.assertIn('aria-label="Dark-background previews"', markup)
        self.assertIn('aria-label="Small-size previews"', markup)
        self.assertEqual(3, markup.count('class="size"'))
        self.assertIn('width="64" height="64"', markup)
        self.assertIn('width="32" height="32"', markup)
        self.assertIn('width="16" height="16"', markup)

    def test_home_snapshot_is_not_overlapped_by_following_section(self):
        css = (ROOT / "assets/css/humach-design.css").read_text(encoding="utf-8")
        self.assertIn(".snapshot { position: relative; z-index: 2; padding-top:", css)
        self.assertNotIn("margin-top: -1.2rem", css)
        self.assertIn(".hero-art-panel { position: relative;", css)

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
