from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / 'frontend'
PAGES = [
    'index.html', 'services.html', 'residential.html', 'commercial.html',
    'termite.html', 'pests.html', 'rodent-pipeline.html',
    'pest-library.html', 'contact.html',
]


class RenderStaticDeploymentTests(unittest.TestCase):
    def test_render_blueprint_publishes_frontend_as_static_site(self):
        config = (ROOT / 'render.yaml').read_text()
        for value in (
            'type: web', 'runtime: static', 'branch: main',
            'rootDir: frontend', 'staticPublishPath: .',
            'autoDeployTrigger: commit',
        ):
            self.assertIn(value, config)
        self.assertNotIn('startCommand:', config)

    def test_all_nine_pages_and_linked_assets_exist_in_publish_root(self):
        for page in PAGES:
            self.assertTrue((FRONTEND / page).is_file(), page)
        for asset in (
            'assets/css/styles.css', 'assets/css/cinematic.css',
            'assets/css/home-experience.css', 'assets/js/main.js',
            'assets/js/cinematic.js', 'assets/js/home-experience.js',
            'assets/images/services/termite.jpg',
        ):
            self.assertTrue((FRONTEND / asset).is_file(), asset)

    def test_render_security_headers_are_configured(self):
        config = (ROOT / 'render.yaml').read_text()
        for header in (
            'X-Content-Type-Options', 'Referrer-Policy',
            'X-Frame-Options', 'Permissions-Policy',
        ):
            self.assertIn(header, config)

    def test_deployment_notes_keep_live_enquiry_and_production_gates_clear(self):
        readme = (FRONTEND / 'README.md').read_text()
        self.assertIn('preview-only', readme)
        self.assertIn('Live processing must remain disabled', readme)
        self.assertIn('Render', readme)


if __name__ == '__main__':
    unittest.main()
