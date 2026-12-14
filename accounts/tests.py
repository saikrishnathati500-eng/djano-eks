from django.test import TestCase


class AccountsTests(TestCase):
    def test_registration_page_loads(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
