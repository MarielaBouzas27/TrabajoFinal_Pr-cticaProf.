from django import forms
from django.forms import inlineformset_factory
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Submit, HTML
from .models import Pedido, ItemPedido

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['cliente', 'telefono']
        widgets = {
            'cliente': forms.TextInput(attrs={'placeholder': 'Ej: Juan Pérez', 'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'placeholder': 'Ej: 1122334455', 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_tag = False  # No envolver en <form>, ya está en el template


class ItemPedidoForm(forms.ModelForm):
    class Meta:
        model = ItemPedido
        fields = ['ingrediente', 'cantidad', 'precio_unitario']
        widgets = {
            'ingrediente': forms.TextInput(attrs={'placeholder': 'Ej: Jamón, Queso', 'class': 'form-control'}),
            'cantidad': forms.NumberInput(attrs={'min': '1', 'class': 'form-control'}),
            'precio_unitario': forms.NumberInput(attrs={'step': '0.01', 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['ingrediente'].required = True
        self.fields['cantidad'].required = True
        self.fields['precio_unitario'].required = True


ItemPedidoFormSet = inlineformset_factory(
    Pedido,
    ItemPedido,
    form=ItemPedidoForm,
    extra=1,
    min_num=1,
    validate_min=True,
    can_delete=True,
    fields=['ingrediente', 'cantidad', 'precio_unitario'],
    validate_max=False,  # No límite máximo
)