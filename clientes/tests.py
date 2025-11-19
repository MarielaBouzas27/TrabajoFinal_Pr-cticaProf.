from django.test import TestCase
from .models import Cliente

# Create your tests here.

class ClienteModelTest(TestCase):
    def test_crear_cliente(self):
        c = Cliente.objects.create(
            nombre="Juan",
            apellido="Pérez",
            documento="12345678",
            email="juan@mail.com",
            telefono="123456",
            direccion="Calle 123"
        )
        self.assertEqual(str(c), "Juan Pérez")