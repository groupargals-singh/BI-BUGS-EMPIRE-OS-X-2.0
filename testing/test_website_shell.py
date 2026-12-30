from pathlib import Path
import unittest
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / 'frontend'
HOME = FRONTEND / 'index.html'
CONTACT = FRONTEND / 'contact.html'
CSS = FRONTEND / 'assets/css/styles.css'
CINEMA_CSS = FRONTEND / 'assets/css/cinematic.css'
HOME_CSS = FRONTEND / 'assets/css/home-experience.css'
JS = FRONTEND / 'assets/js/main.js'
CINEMA_JS = FRONTEND / 'assets/js/cinematic.js'

class WebsiteShellTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = HOME.read_text(encoding='utf-8')
        cls.contact = CONTACT.read_text(encoding='utf-8')
        cls.css = CSS.read_text(encoding='utf-8')
        cls.cinema_css = CINEMA_CSS.read_text(encoding='utf-8')
        cls.home_css = HOME_CSS.read_text(encoding='utf-8')
        cls.js = JS.read_text(encoding='utf-8')
        cls.cinema_js = CINEMA_JS.read_text(encoding='utf-8')

    def test_semantic_home_document_and_nine_page_navigation(self):
        self.assertIn('<html lang="hi">', self.html)
        self.assertIn('name="viewport"', self.html)
        self.assertIn('<main>', self.html)
        self.assertIn('<header', self.html)
        self.assertIn('<footer', self.html)
        for page in ('services.html','residential.html','commercial.html','termite.html','pests.html','rodent-pipeline.html','pest-library.html','contact.html'):
            self.assertIn(page, self.html)

    def test_homepage_has_long_scrolling_sections_and_complete_service_grid(self):
        soup = BeautifulSoup(self.html, 'html.parser')
        self.assertGreaterEqual(len(soup.select('main > section')), 8)
        self.assertEqual(len(soup.select('.home-service-card')), 8)
        self.assertTrue(soup.select_one('#services'))
        self.assertTrue(soup.select_one('#how-it-works'))
        self.assertTrue(soup.select_one('#faq'))
        self.assertTrue(soup.select_one('.home-contact-band a[href="contact.html"]'))

    def test_each_home_service_card_has_relevant_photo_and_real_page_link(self):
        soup = BeautifulSoup(self.html, 'html.parser')
        expected = {'residential.html':'fogging.jpg','commercial.html':'warehouse.jpg','termite.html':'termite.jpg','pests.html':'cockroach.jpg','rodent-pipeline.html':'rodent.jpg','pest-library.html':'kitchen.jpg','services.html':'fumigation.jpg'}
        for href, photo in expected.items():
            card = soup.select_one(f'.home-service-card[href="{href}"]')
            self.assertIsNotNone(card, href)
            self.assertIn(photo, card.select_one('img')['src'])
            self.assertTrue(card.select_one('h3').get_text(strip=True))

    def test_owner_supplied_contact_details_and_address_are_exact(self):
        for value in ('BI-BUGS Pest Control Services Pvt Ltd','7049967806','7869120139','bibugspest24@gmail.com','Morena','476001'):
            self.assertIn(value, self.contact)

    def test_enquiry_form_is_preview_only_and_owner_only(self):
        self.assertIn('id="enquiry-form"', self.contact)
        self.assertIn('Every enquiry is intended for the business owner', self.contact)
        self.assertIn('Pipeline, drain or sewer pest issue', self.contact)
        self.assertIn('does not send, save or store', self.contact)
        for field in ('name','mobile','email','problem'):
            self.assertIn(f'name="{field}"', self.contact)

    def test_no_unverified_business_claims_or_fake_work(self):
        joined = (self.html + self.contact).lower()
        for forbidden in ('100% guaranteed','iso certified','best in india','customer rating'):
            self.assertNotIn(forbidden, joined)
        self.assertIn('illustrative stock', self.html.lower())
        self.assertIn('not proof', self.contact.lower())

    def test_bilingual_switch_and_accessible_navigation(self):
        self.assertIn('data-lang="hi"', self.html)
        self.assertIn('data-lang="en"', self.html)
        self.assertIn('aria-expanded="false"', self.html)
        self.assertIn('aria-controls="cinema-nav"', self.html)
        self.assertIn("setAttribute('aria-expanded'", self.cinema_js)
        self.assertIn("classList.toggle('is-open'", self.cinema_js)

    def test_cinematic_depth_3d_motion_and_mobile_fallback(self):
        for token in ('perspective(','rotateY(','@keyframes cinemaImageReveal','prefers-reduced-motion:reduce'):
            self.assertIn(token, self.cinema_css)
        for token in ('.home-depth-art','depth-orbit','home-service-card:hover','@media(max-width:650px)'):
            self.assertIn(token, self.home_css)
        self.assertIn('pointermove', self.cinema_js)

    def test_faq_is_accessible_and_truthful_about_preview_and_ai(self):
        soup = BeautifulSoup(self.html, 'html.parser')
        details = soup.select('#faq details')
        self.assertGreaterEqual(len(details), 4)
        for item in details:
            self.assertTrue(item.find('summary').get_text(strip=True))
        self.assertIn('not a confirmed diagnosis or treatment recommendation', self.html.lower())

    def test_service_pages_preserve_owner_approval_and_photo_provenance(self):
        for page in ('services.html','residential.html','commercial.html','termite.html','pests.html','rodent-pipeline.html'):
            html=(FRONTEND/page).read_text(encoding='utf-8')
            self.assertIn('OWNER CONFIRMATION REQUIRED', html, page)
            self.assertIn('cinematic.css', html, page)
        sources=(FRONTEND/'assets/images/services/SOURCES.md').read_text(encoding='utf-8')
        self.assertIn('not BI-BUGS employees', sources)

if __name__ == '__main__':
    unittest.main()
