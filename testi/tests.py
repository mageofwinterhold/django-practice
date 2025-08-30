from django.test import SimpleTestCase
from django.urls import reverse

class test_answer(SimpleTestCase):
    def test_url(self):
        response = self.client.get('/test/')
        self.assertEqual(response.status_code,200)

    def test_check_name(self):
        response = self.client.get(reverse('t'))
        self.assertEqual(response.status_code,200)

    def test_template(self):
        response = self.client.get(reverse('t'))
        self.assertTemplateUsed(response,'home.html')    

    def test_content(self):
        response = self.client.get('/test/')
        self.assertContains(response,"<h1>hello world</h1>")
