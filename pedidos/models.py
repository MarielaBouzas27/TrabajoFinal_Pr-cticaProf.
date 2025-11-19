from django.db import models
from django.urls import reverse

class Pedido(models.Model):
    """Modelo principal: Un pedido de pizza con datos del cliente"""
    cliente = models.CharField(max_length=100, verbose_name='Nombre del Cliente')
    telefono = models.CharField(max_length=15, verbose_name='Teléfono')
    fecha = models.DateTimeField(auto_now_add=True, verbose_name='Fecha del Pedido')
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='Total')

    class Meta:
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'
        ordering = ['-fecha']

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente}"

    def get_absolute_url(self):
        return reverse('pedido_detail', kwargs={'pk': self.pk})

    def calcular_total(self):
        """Calcula el total sumando todos los items"""
        self.total = sum(item.subtotal for item in self.items.all())
        self.save(update_fields=['total'])


class ItemPedido(models.Model):
    """Modelo del Formset: Cada línea de ingrediente/pizza en el pedido"""
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='items')
    ingrediente = models.CharField(max_length=50, verbose_name='Ingrediente')
    cantidad = models.PositiveIntegerField(default=1, verbose_name='Cantidad')
    precio_unitario = models.DecimalField(max_digits=5, decimal_places=2, verbose_name='Precio Unitario')

    class Meta:
        verbose_name = 'Item del Pedido'
        verbose_name_plural = 'Items del Pedido'
        ordering = ['id']

    def __str__(self):
        return f"{self.ingrediente} x {self.cantidad}"

    @property
    def subtotal(self):
        """Propiedad calculada: cantidad * precio"""
        return self.cantidad * self.precio_unitario

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.pedido.calcular_total()  # Actualiza el total del pedido