from django.db import models
from clientes.models import Cliente
from productos.models import Producto

# Create your models here.

class Venta(models.Model):
    codigo = models.CharField(max_length=20, unique=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Venta {self.codigo}"

class ItemVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name='items')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        self.subtotal = self.cantidad * self.precio_unitario
        super().save(*args, **kwargs)        # Update the total of the associated sale
        self.venta.total = sum(item.subtotal for item in self.venta.items.all())
        self.venta.save() 
        
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=ItemVenta)
def descontar_stock(sender, instance, created, **kwargs):
    if created:
        producto = instance.producto
        cantidad = instance.cantidad
        if producto.stock >= cantidad:
            producto.stock -= cantidad
            producto.save()
        else:
            raise ValueError(f"Stock insuficiente para {producto.nombre}") 