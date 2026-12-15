from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class StoreViewTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Dog Supplies', slug='dog-supplies')
        self.product = Product.objects.create(
            category=self.category,
            name='Chew Toy',
            slug='chew-toy',
            description='A durable chew toy.',
            price='12.99',
            stock=8,
        )

    def test_product_list_contains_active_product(self):
        response = self.client.get(reverse('store:product_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Chew Toy')

    def test_product_detail_displays_product(self):
        response = self.client.get(reverse('store:product_detail', args=[self.product.slug]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'A durable chew toy.')

    def test_inactive_product_returns_404(self):
        self.product.is_active = False
        self.product.save()

        response = self.client.get(reverse('store:product_detail', args=[self.product.slug]))

        self.assertEqual(response.status_code, 404)
