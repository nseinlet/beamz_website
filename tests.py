from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory, SimpleTestCase
from django.urls import resolve
from django.utils.translation import override


class BucklingPageTests(SimpleTestCase):
    def render_path(self, path, language):
        request = RequestFactory().get(path)
        request.user = AnonymousUser()
        with override(language):
            return resolve(path).func(request)

    def test_localized_pages(self):
        for language, heading in (
            ('en', 'Buckling analysis of a 2D structure'),
            ('fr', "Analyse du flambement d'une structure en 2D"),
        ):
            for suffix in ('', '/'):
                with self.subTest(language=language, suffix=suffix):
                    response = self.render_path(f'/{language}/features/buckling{suffix}', language)
                    self.assertEqual(response.status_code, 200)
                    self.assertContains(response, heading)
                    self.assertContains(response, f'<link rel="canonical" href="https://testserver/{language}/features/buckling">')
                    self.assertContains(response, f'class="dropdown-item" href="/{language}/features/buckling"')

    def test_pricing_links_to_localized_page(self):
        for language in ('en', 'fr'):
            with self.subTest(language=language):
                response = self.render_path(f'/{language}/pricing', language)
                self.assertContains(response, f'<td scope="row"><a href="/{language}/features/buckling">')
