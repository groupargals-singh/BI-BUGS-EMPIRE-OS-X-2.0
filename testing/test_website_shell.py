from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "frontend" / "index.html"
CSS = ROOT / "frontend" / "assets" / "css" / "styles.css"
JS = ROOT / "frontend" / "assets" / "js" / "main.js"


class WebsiteShellTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = HTML.read_text(encoding="utf-8")
        cls.css = CSS.read_text(encoding="utf-8")
        cls.js = JS.read_text(encoding="utf-8")

    def test_semantic_document_and_mobile_viewport(self):
        self.assertIn('<html lang="hi">', self.html)
        self.assertIn('name="viewport"', self.html)
        self.assertIn('<main id="main">', self.html)
        self.assertIn('<header', self.html)
        self.assertIn('<footer', self.html)
        self.assertIn('href="#contact"', self.html)
        self.assertIn('href="#address"', self.html)
        self.assertIn('href="#work"', self.html)

    def test_owner_supplied_identity_contact_and_address_are_exact(self):
        for value in ("BI-BUGS Pest Control Services Pvt Ltd", "7049967806", "7869120139",
                      "bibugspest24@gmail.com", "Near Railway Station", "Manohar Nagar",
                      "Tussi Pura", "Morena", "476001"):
            self.assertIn(value, self.html)

    def test_no_unverified_business_claims_or_fabricated_work(self):
        for forbidden in ("100% guaranteed", "ISO certified", "best in India", "customer rating", "26°30"):
            self.assertNotIn(forbidden.lower(), self.html.lower())
        self.assertIn("publication permission", self.html)
        self.assertIn("Work stories are on the way", self.html)

    def test_enquiry_form_is_preview_only_and_has_no_network_or_storage(self):
        self.assertIn('<form id="enquiry-form"', self.html)
        self.assertIn("Preview only", self.html)
        self.assertIn("not sent or saved", self.js)
        self.assertIn("event.preventDefault()", self.js)
        self.assertNotIn("fetch(", self.js)
        self.assertNotIn("XMLHttpRequest", self.js)
        self.assertNotIn("localStorage", self.js)
        self.assertNotIn("sessionStorage", self.js)
        self.assertIn('name="name"', self.html)
        self.assertIn('name="mobile"', self.html)
        self.assertIn('name="email"', self.html)
        self.assertIn('name="problem"', self.html)
        self.assertIn('value="termites"', self.html)
        self.assertIn('value="pipeline-drain-sewer-pest-issue"', self.html)
        self.assertIn('value="unsure"', self.html)

    def test_owner_only_destination_and_required_problem_categories(self):
        self.assertIn("Every enquiry is intended for the business owner", self.html)
        self.assertIn("Pipeline, drain or sewer pest issue", self.html)
        self.assertNotIn("khad bhandar", self.html.lower())

    def test_location_selectors_fail_closed_until_source_is_verified(self):
        self.assertIn('select disabled aria-disabled="true"', self.html)
        self.assertIn("Location data is being verified", self.html)
        self.assertNotIn("navigator.geolocation", self.js)

    def test_bilingual_switch_updates_content_without_persisting_preference(self):
        self.assertIn('data-lang="hi"', self.html)
        self.assertIn('data-lang="en"', self.html)
        self.assertIn("element.dataset[selected]", self.js)
        self.assertNotIn("localStorage", self.js)
        self.assertNotIn("sessionStorage", self.js)

    def test_mobile_navigation_updates_accessible_state(self):
        self.assertIn("aria-expanded", self.html)
        self.assertIn('aria-controls="primary-navigation"', self.html)
        self.assertIn("setAttribute('aria-expanded'", self.js)
        self.assertIn("classList.toggle('is-open'", self.js)

    def test_responsive_and_reduced_motion_styles_exist(self):
        self.assertIn("@media (max-width: 700px)", self.css)
        self.assertIn("@media (prefers-reduced-motion: reduce)", self.css)
        self.assertIn(":focus-visible", self.css)

    def test_services_experience_is_present_and_reachable(self):
        self.assertIn('href="#services"', self.html)
        self.assertIn('id="services"', self.html)
        self.assertIn('id="services-title"', self.html)
        self.assertIn('data-en="Services"', self.html)
        self.assertIn('data-hi="सेवाएँ"', self.html)
        self.assertIn('href="#contact"', self.html)

    def test_services_catalogue_does_not_claim_blocked_services_are_available(self):
        self.assertIn("OWNER VERIFICATION IN PROGRESS", self.html)
        self.assertIn("capability", self.html.lower())
        self.assertIn("safety", self.html.lower())
        self.assertIn("confirmed capability", self.html.lower())
        self.assertIn("Pipeline / drain / sewer pest-control requests", self.html)
        self.assertIn("not plumbing, cleaning or utility maintenance", self.html)
        self.assertNotIn("WDS-001", self.html)
        self.assertNotIn("available services", self.html.lower())
        self.assertIn(".services-status-panel", self.css)
        self.assertIn(".services-core", self.css)
        self.assertIn("@media(max-width:700px)", self.css)

    def test_preview_form_validates_name_and_indian_mobile_without_sending_data(self):
        self.assertIn('minlength="2"', self.html)
        self.assertIn("function validateName()", self.js)
        self.assertIn("function validateMobile()", self.js)
        self.assertIn("/^\\d{10}$/", self.js)
        self.assertIn("value.startsWith('+91')", self.js)
        self.assertIn("nameField.setCustomValidity", self.js)
        self.assertIn("mobileField.setCustomValidity", self.js)
        self.assertIn("event.preventDefault()", self.js)
        self.assertNotIn("fetch(", self.js)

    def test_mobile_navigation_supports_escape_and_restores_focus(self):
        self.assertIn("event.key === 'Escape'", self.js)
        self.assertIn("closeNavigation({ returnFocus: true })", self.js)
        self.assertIn("navToggle?.focus()", self.js)


    def test_manual_address_fallback_and_optional_postal_pin_are_present(self):
        self.assertIn('name="address"', self.html)
        self.assertIn('name="postal_pin"', self.html)
        self.assertIn('autocomplete="street-address"', self.html)
        self.assertIn('autocomplete="postal-code"', self.html)
        self.assertIn('data-en-placeholder=', self.html)
        self.assertIn('data-hi-placeholder=', self.html)
        self.assertIn('value="other"', self.html)
        self.assertIn('maxlength="6"', self.html)
        self.assertIn('pattern="[0-9]{6}"', self.html)
        self.assertIn('select disabled aria-disabled="true"', self.html)

    def test_language_switch_updates_accessible_labels_and_placeholders(self):
        self.assertIn('data-en-aria-label=', self.html)
        self.assertIn('data-hi-aria-label=', self.html)
        self.assertIn("[data-en-aria-label][data-hi-aria-label]", self.js)
        self.assertIn("[data-en-placeholder][data-hi-placeholder]", self.js)
        self.assertIn("setAttribute('aria-label'", self.js)
        self.assertIn("setAttribute('placeholder'", self.js)
        self.assertIn("document.title = document.querySelector('title')?.dataset[selected]", self.js)
        self.assertIn('data-en-placeholder="10-digit mobile number"', self.html)

if __name__ == "__main__":
    unittest.main()


class WebsiteMarkupIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from html.parser import HTMLParser

        class Collector(HTMLParser):
            VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

            def __init__(self):
                super().__init__(convert_charrefs=True)
                self.ids = []
                self.fragments = []
                self.controls = []
                self.labels = []
                self.labelled_controls = set()
                self.labelled_objects = set()
                self.heading_one = 0
                self.stack = []

            def handle_starttag(self, tag, attrs):
                attrs = dict(attrs)
                if attrs.get("id"):
                    self.ids.append(attrs["id"])
                if tag == "a" and attrs.get("href", "").startswith("#"):
                    self.fragments.append(attrs["href"][1:])
                if tag == "label":
                    self.labels.append({"for": attrs.get("for"), "controls": []})
                    if attrs.get("for"):
                        self.labelled_controls.add(attrs["for"])
                if tag in {"input", "select", "textarea"}:
                    self.controls.append(attrs)
                    if self.labels:
                        self.labels[-1]["controls"].append(attrs)
                        self.labelled_objects.add(id(attrs))
                        if attrs.get("id") or attrs.get("name"):
                            self.labelled_controls.add(attrs.get("id") or attrs.get("name"))
                if tag == "h1":
                    self.heading_one += 1
                if tag not in self.VOID:
                    self.stack.append(tag)

            def handle_endtag(self, tag):
                if tag == "label" and self.labels:
                    self.labels.pop()
                if tag in self.stack:
                    self.stack = self.stack[:len(self.stack) - 1 - self.stack[::-1].index(tag)]

        cls.parser = Collector()
        cls.parser.feed(HTML.read_text(encoding="utf-8"))

    def test_internal_fragment_links_resolve_and_ids_are_unique(self):
        ids = self.parser.ids
        self.assertEqual(len(ids), len(set(ids)), "HTML id attributes must be unique")
        missing = sorted(set(self.parser.fragments) - set(ids))
        self.assertEqual(missing, [], f"Unresolved in-page links: {missing}")

    def test_single_primary_heading_and_form_controls_have_labels(self):
        self.assertEqual(self.parser.heading_one, 1)
        labelled = self.parser.labelled_controls
        for control in self.parser.controls:
            if control.get("type") == "hidden":
                continue
            identifier = control.get("id") or control.get("name")
            self.assertTrue(id(control) in self.parser.labelled_objects or identifier in labelled or control.get("aria-label") or control.get("aria-labelledby"),
                            f"Form control lacks an associated label: {control}")


class WebsiteExperienceExpansionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = HTML.read_text(encoding="utf-8")
        cls.css = CSS.read_text(encoding="utf-8")
        cls.js = JS.read_text(encoding="utf-8")

    def test_problem_guide_uses_existing_categories_and_does_not_claim_service_availability(self):
        import re
        choices = re.findall(r'data-problem-choice="([^"]+)"', self.html)
        self.assertEqual(len(choices), 13)
        self.assertEqual(len(choices), len(set(choices)))
        for value in choices:
            self.assertIn(f'value="{value}"', self.html)
            self.assertIn(value, self.js)
        self.assertIn('href="#problem-guide"', self.html)
        self.assertIn('href="#how-it-works"', self.html)
        self.assertIn('id="problem-guide"', self.html)
        self.assertIn('data-problem-choice="termites"', self.html)
        self.assertIn('data-problem-choice="cockroaches"', self.html)
        self.assertIn('data-problem-choice="pipeline-drain-sewer-pest-issue"', self.html)
        self.assertIn('id="problem-selection-status"', self.html)
        self.assertIn("not a diagnosis or confirmation that a service is available", self.html)
        self.assertIn("problemSelect.value = value", self.js)
        self.assertIn("aria-pressed", self.js)

    def test_journey_steps_preserve_owner_review_and_scope_gates(self):
        self.assertIn('id="how-it-works"', self.html)
        self.assertIn("Owner reviews the enquiry", self.html)
        self.assertIn("Service capability, safety requirements and location coverage", self.html)
        self.assertIn("No automatic promises", self.html)

    def test_faq_is_accessible_and_truthful_about_preview_and_ai_limits(self):
        self.assertIn('id="faq"', self.html)
        self.assertIn("Is the enquiry form live?", self.html)
        self.assertIn("Can I upload a photo or get an AI diagnosis?", self.html)
        self.assertIn("not a confirmed diagnosis or treatment recommendation", self.html)
        self.assertIn("<details data-reveal>", self.html)
        self.assertIn("<summary", self.html)

    def test_mobile_quick_actions_and_reduced_motion_3d_fallback_exist(self):
        self.assertIn('class="mobile-quick-actions"', self.html)
        self.assertIn('href="tel:+917049967806"', self.html)
        self.assertIn(".hero-art{perspective:", self.css)
        self.assertIn("IntersectionObserver", self.js)
        self.assertIn("[data-reveal].is-visible", self.css)
        self.assertIn("prefers-reduced-motion:reduce", self.css)
        self.assertIn("window.matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)')", self.js)

    def test_no_external_ai_or_3d_runtime_added(self):
        self.assertNotIn("three.module.js", self.html)
        self.assertNotIn("api.openai.com", self.js)
        self.assertNotIn("fetch(", self.js)
        self.assertNotIn("localStorage", self.js)
        self.assertNotIn("navigator.geolocation", self.js)


class WebsiteAccessibilityRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from bs4 import BeautifulSoup
        cls.soup = BeautifulSoup(HTML.read_text(encoding="utf-8"), "html.parser")

    def test_heading_outline_does_not_skip_levels(self):
        levels = [int(tag.name[1]) for tag in self.soup.select("h1,h2,h3,h4,h5,h6")]
        self.assertTrue(levels)
        self.assertEqual(levels.count(1), 1)
        previous = 0
        for level in levels:
            self.assertLessEqual(level, previous + 1, f"Heading level jumps from h{previous} to h{level}")
            previous = level

    def test_interactive_controls_have_text_or_accessible_names(self):
        for control in self.soup.select("button, a"):
            if control.name == "a" and not control.get("href"):
                self.fail(f"Link has no destination: {control}")
            if control.name == "a" and control.get("href", "").startswith("#"):
                continue  # Fragment destinations are validated by WebsiteMarkupIntegrityTests.
            name = control.get("aria-label") or control.get("aria-labelledby") or control.get_text(" ", strip=True)
            self.assertTrue(name, f"Interactive control has no accessible name: {control}")

    def test_language_switcher_exposes_pressed_state(self):
        buttons = self.soup.select(".language-switch button[data-lang]")
        self.assertEqual({b.get("data-lang") for b in buttons}, {"hi", "en"})
        self.assertTrue(all(b.get("aria-pressed") in {"true", "false"} for b in buttons))
        self.assertEqual(sum(b.get("aria-pressed") == "true" for b in buttons), 1)

    def test_disclosure_widgets_have_named_summaries(self):
        disclosures = self.soup.select("details")
        self.assertTrue(disclosures)
        for disclosure in disclosures:
            summary = disclosure.find("summary", recursive=False)
            self.assertIsNotNone(summary, f"Disclosure has no summary: {disclosure}")
            self.assertTrue(summary.get_text(" ", strip=True), f"Disclosure summary is empty: {disclosure}")


class WebsitePestKnowledgeLibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from bs4 import BeautifulSoup
        cls.soup = BeautifulSoup(HTML.read_text(encoding="utf-8"), "html.parser")
        cls.css = CSS.read_text(encoding="utf-8")

    def test_pest_library_covers_eight_common_concerns_with_bilingual_clues(self):
        section = self.soup.select_one("#pest-library")
        self.assertIsNotNone(section)
        cards = section.select("details.pest-fact")
        self.assertEqual(len(cards), 8)
        for card in cards:
            summary = card.find("summary", recursive=False)
            self.assertIsNotNone(summary)
            self.assertTrue(summary.select_one(".pest-fact-name").get_text(strip=True))
            clue = card.find("p", recursive=False)
            self.assertIsNotNone(clue)
            self.assertTrue(clue.get("data-en"))
            self.assertTrue(clue.get("data-hi"))

    def test_pest_library_is_educational_not_diagnosis_or_service_promise(self):
        section = self.soup.select_one("#pest-library")
        self.assertTrue(section.select_one('[data-en*="not a diagnosis"]'))
        self.assertTrue(section.select_one('[data-en*="Do not touch"]'))
        self.assertIn("#pest-library", [a.get("href") for a in self.soup.select("nav a")])
        self.assertIn(".pest-fact[open] .pest-fact-mark", self.css)
        self.assertIn(".pest-library-grid{grid-template-columns:1fr}", self.css)

    def test_hero_uses_photographic_visual_with_css_depth(self):
        self.assertIn("Pest concern?", self.soup.select_one("h1").get("data-en", ""))
        self.assertIn("कीट समस्या?", self.soup.select_one("h1").get("data-hi", ""))
        hero = self.soup.select_one(".hero-photo-art")
        self.assertIsNotNone(hero)
        image = hero.select_one(".hero-photo-frame img")
        self.assertEqual(image.get("src"), "assets/images/inspection-visual.jpg")
        self.assertTrue(image.get("alt"))
        self.assertIsNotNone(hero.select_one(".photo-float-card"))
        self.assertIn("perspective:1400px", self.css)
        self.assertIn("rotateY(-13deg)", self.css)
        self.assertIn("@media(prefers-reduced-motion:reduce)", self.css)

    def test_visual_showcase_uses_local_images_and_discloses_illustrative_status(self):
        section = self.soup.select_one(".visual-showcase")
        self.assertIsNotNone(section)
        cards = section.select(".visual-card")
        self.assertEqual(len(cards), 6)
        for card in cards:
            image = card.select_one("img")
            self.assertTrue(image.get("src", "").startswith("assets/images/"))
            self.assertTrue(image.get("alt"))
        self.assertIn("not photographs of BI-BUGS staff", str(section))
        self.assertIn(".visual-card:hover", self.css)
        self.assertIn(".visual-card-grid", self.css)
