from pathlib import Path
import unittest
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1] / 'frontend'
PAGES = ['index.html','services.html','residential.html','commercial.html','termite.html','pests.html','rodent-pipeline.html','pest-library.html','contact.html']

class Markup(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.images=[]; self.ids=[]
    def handle_starttag(self, tag, attrs):
        d=dict(attrs)
        if tag=='a' and d.get('href'): self.links.append(d['href'])
        if tag=='img': self.images.append(d)
        if d.get('id'): self.ids.append(d['id'])

class MultiPageVisualWebsiteTests(unittest.TestCase):
    def test_nine_pages_exist_and_have_shared_navigation(self):
        self.assertEqual(len(PAGES),9)
        for page in PAGES:
            path=ROOT/page; self.assertTrue(path.is_file(),page)
            html=path.read_text()
            if page != 'index.html':
                self.assertIn('cinematic.css',html,page)
                self.assertIn('cinema-header',html,page)
            self.assertIn('contact.html',html,page)
    def test_all_internal_page_links_resolve(self):
        for page in PAGES:
            parser=Markup(); parser.feed((ROOT/page).read_text())
            for href in parser.links:
                if href.startswith(('http:','https:','tel:','mailto:','#','javascript:')): continue
                target=href.split('?',1)[0].split('#',1)[0]
                if target: self.assertTrue((ROOT/target).is_file(),f'{page}: {href}')
    def test_internal_fragment_links_resolve_across_all_pages(self):
        from urllib.parse import urldefrag, urlsplit
        documents = {}
        for page in PAGES:
            parser = Markup(); parser.feed((ROOT/page).read_text())
            documents[page] = (parser, set(parser.ids))
        for page, (parser, _) in documents.items():
            for href in parser.links:
                if href.startswith(('http:','https:','tel:','mailto:','javascript:')):
                    continue
                parts = urlsplit(href)
                target = parts.path or page
                if not parts.fragment:
                    continue
                self.assertIn(target, documents, f'{page}: missing fragment target page {href}')
                self.assertIn(parts.fragment, documents[target][1], f'{page}: missing fragment {href}')

    def test_service_pages_use_local_photo_assets(self):
        for page in PAGES[1:]:
            parser=Markup(); parser.feed((ROOT/page).read_text())
            imgs=[x for x in parser.images if x.get('src','').startswith('assets/images/services/')]
            self.assertGreaterEqual(len(imgs),1,page)
            for img in imgs:
                self.assertTrue((ROOT/img['src']).is_file(),f'{page}: {img["src"]}')
                self.assertTrue(img.get('alt'),page)
    def test_termite_page_never_uses_unrelated_pest_or_warehouse_photos(self):
        parser = Markup(); parser.feed((ROOT/'termite.html').read_text())
        service_images = [img for img in parser.images
                          if img.get('src','').startswith('assets/images/services/')]
        self.assertGreaterEqual(len(service_images), 7)
        for img in service_images:
            self.assertEqual(img.get('src'), 'assets/images/services/termite.jpg',
                             f"Termite page has unrelated image: {img.get('src')}")
            self.assertTrue(img.get('alt','').strip())

    def test_common_pest_service_cards_open_their_matching_information_sections(self):
        parser = Markup(); parser.feed((ROOT/'pests.html').read_text())
        for fragment in ('#cockroach', '#bed-bugs', '#ants'):
            self.assertIn(fragment, parser.links)
        ids = set(parser.ids)
        for fragment in ('cockroach', 'bed-bugs', 'ants'):
            self.assertIn(fragment, ids)

    def test_contact_page_contains_preview_only_owner_enquiry_form(self):
        html=(ROOT/'contact.html').read_text()
        self.assertIn('id="enquiry-form"',html)
        self.assertIn('7049967806',html)
        self.assertIn('7869120139',html)
        self.assertIn('bibugspest24@gmail.com',html)
        self.assertIn('does not send, save or store',html)
        self.assertIn("elements.namedItem('problem')",(ROOT/'assets/js/cinematic.js').read_text())
    def test_service_copy_does_not_promise_unapproved_capability(self):
        for page in PAGES[1:]:
            html=(ROOT/page).read_text()
            if page != 'contact.html': self.assertIn('OWNER CONFIRMATION REQUIRED',html,page)
            self.assertIn('Owner करेंगे',html,page) if page=='services.html' else None
    def test_every_topic_page_has_a_unique_deep_dive_section(self):
        expected = {
            'services.html': 6, 'residential.html': 4, 'commercial.html': 4,
            'termite.html': 4, 'pests.html': 5, 'rodent-pipeline.html': 4,
            'pest-library.html': 5,
        }
        for page, count in expected.items():
            html = (ROOT/page).read_text()
            self.assertIn('page-deep-dive', html, page)
            self.assertEqual(html.count('class="deep-dive-card"'), count, page)
            self.assertIn('इस विषय पर Enquiry', html, page)

    def test_contact_page_has_owner_enquiry_preparation_steps(self):
        html = (ROOT/'contact.html').read_text()
        self.assertIn('contact-next-steps', html)
        self.assertIn('सटीक जगह', html)
        self.assertIn('Owner समीक्षा', html)

    def test_photo_provenance_and_no_fake_work_disclosure(self):
        sources=ROOT/'assets/images/services/SOURCES.md'
        self.assertTrue(sources.is_file())
        self.assertIn('not BI-BUGS employees',sources.read_text())
        self.assertIn('not BI-BUGS',sources.read_text())
    def test_cinematic_css_has_depth_motion_and_reduced_motion_support(self):
        css=(ROOT/'assets/css/cinematic.css').read_text()
        self.assertIn('perspective(',css)
        self.assertIn('rotateY(',css)
        self.assertIn('@keyframes cinemaImageReveal',css)
        self.assertIn('prefers-reduced-motion:reduce',css)

if __name__=='__main__': unittest.main()
