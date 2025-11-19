from django.views.generic import ListView, CreateView, DetailView
from django.urls import reverse_lazy
from django.db import transaction
from django.contrib import messages
from .models import Venta, ItemVenta
from .forms import VentaForm, ItemVentaFormSet

class VentaListView(ListView):
    model = Venta
    template_name = 'ventas/venta_list.html'
    paginate_by = 10

class VentaCreateView(CreateView):
    model = Venta
    form_class = VentaForm
    template_name = 'ventas/venta_form.html'
    success_url = reverse_lazy('ventas:list')

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['items'] = ItemVentaFormSet(self.request.POST)
        else:
            data['items'] = ItemVentaFormSet()
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        items = context['items']
        with transaction.atomic():
            self.object = form.save(commit=False)
            self.object.codigo = f"V-{Venta.objects.count() + 1:04d}"
            self.object.save()
            if items.is_valid():
                total = 0
                for item in items:
                    if item.cleaned_data and not item.cleaned_data.get('DELETE', False):
                        producto = item.cleaned_data['producto']
                        cantidad = item.cleaned_data['cantidad']
                        if producto.stock < cantidad:
                            raise ValueError(f"Stock insuficiente para {producto.nombre}")
                        producto.stock -= cantidad
                        producto.save()
                        item.instance.venta = self.object
                        item.instance.precio_unitario = producto.precio
                        item.instance.save()
                        total += item.instance.subtotal
                self.object.total = total
                self.object.save()
                messages.success(self.request, "Venta registrada con éxito.")
                return super().form_valid(form)
            else:
                return self.form_invalid(form)

class VentaDetailView(DetailView):
    model = Venta
    template_name = 'ventas/venta_detail.html'
    