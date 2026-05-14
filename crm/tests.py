from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Product

class ProductTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.product = Product.objects.create(
            name="Ноутбук",
            description="Потужний ігровий ноут",
            stock_quantity=10
        )

    def test_product_listing(self):
        self.client.login(username='testuser', password='password123')
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ноутбук")
