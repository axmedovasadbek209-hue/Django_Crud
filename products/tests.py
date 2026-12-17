from django.test import TestCase
from django.urls import reverse
from .models import Product


class ProductCRUDTests(TestCase):
    def setUp(self):
        self.p = Product.objects.create(name="Olma", price=10000, quantity=5)

    def test_list(self):
        r = self.client.get(reverse('product_list'))
        self.assertContains(r, "Olma")

    def test_create(self):
        r = self.client.post(reverse('product_create'),
                             {'name': 'Nok', 'description': '', 'price': '5000', 'quantity': 3})
        self.assertRedirects(r, reverse('product_list'))
        self.assertTrue(Product.objects.filter(name='Nok').exists())

    def test_detail(self):
        r = self.client.get(reverse('product_detail', args=[self.p.pk]))
        self.assertEqual(r.status_code, 200)

    def test_update(self):
        self.client.post(reverse('product_update', args=[self.p.pk]),
                         {'name': 'Yangi', 'description': '', 'price': '1', 'quantity': 1})
        self.p.refresh_from_db()
        self.assertEqual(self.p.name, 'Yangi')

    def test_delete(self):
        self.client.post(reverse('product_delete', args=[self.p.pk]))
        self.assertFalse(Product.objects.exists())
