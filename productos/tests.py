from django.test import TestCase
from .models import Producto

# Create your tests here.

class ProductoModelTest(TestCase):
    def test_crear_producto(self):
        p = Producto.objects.create(nombre="Pizza", sku="P001", precio=1000, stock=10)
        self.assertEqual(str(p), "Pizza (P001)")
    def test_producto_stock(self):