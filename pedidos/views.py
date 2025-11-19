from django.views.generic import ListView, CreateView, DetailView
from django.contrib import messages
from django.db import transaction
from django.http import HttpResponse
import traceback
from .models import Pedido
from .forms import PedidoForm, ItemPedidoFormSet

class PedidoListView(ListView):
    model = Pedido
    template_name = 'pedidos/pedido_list.html'
    context_object_name = 'pedidos'
    paginate_by = 10

class PedidoCreateView(CreateView):
    model = Pedido
    form_class = PedidoForm
    template_name = 'pedidos/pedido_form.html'
    success_url = '/'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        print(f"📥 REQUEST METHOD: {self.request.method}")  # DEBUG
        
        if self.request.POST:
            print(f"📦 POST DATA: {self.request.POST}")  # DEBUG
            context['formset'] = ItemPedidoFormSet(self.request.POST)
        else:
            print("🟢 GET request - Formset vacío")  # DEBUG
            context['formset'] = ItemPedidoFormSet()
            
        return context

    def form_valid(self, form):
        print("✅ form_valid() ESTÁ SIENDO LLAMADO")  # DEBUG
        
        context = self.get_context_data()
        formset = context['formset']
        
        print(f"📋 Formset válido? {formset.is_valid()}")  # DEBUG
        print(f"❌ Errores formset: {formset.errors}")  # DEBUG
        print(f"❌ Errores no-form: {formset.non_form_errors()}")  # DEBUG

        if not formset.is_valid():
            messages.error(self.request, f'Errores en los items: {formset.errors}')
            return self.form_invalid(form)

        # Filtrar solo forms con datos válidos
        items_con_datos = [
            f for f in formset.forms 
            if f.cleaned_data and f.cleaned_data.get('ingrediente') and not f.cleaned_data.get('DELETE', False)
        ]
        
        print(f"📊 Items con datos válidos: {len(items_con_datos)}")  # DEBUG

        if len(items_con_datos) == 0:
            messages.error(self.request, 'Debe agregar al menos un ingrediente.')
            return self.form_invalid(form)

        try:
            with transaction.atomic():
                self.object = form.save()
                print(f"💾 Pedido guardado con ID: {self.object.id}")  # DEBUG
                
                formset.instance = self.object
                
                # Guardar manualmente cada item
                for i, item_form in enumerate(items_con_datos, 1):
                    item = item_form.save(commit=False)
                    item.pedido = self.object
                    item.save()
                    print(f"  └─ Item {i}: {item.ingrediente} x {item.cantidad}")  # DEBUG
                
                self.object.calcular_total()
                messages.success(self.request, f'✅ Pedido #{self.object.id} creado con {len(items_con_datos)} items.')
                return super().form_valid(form)
                
        except Exception as e:
            error_detalle = traceback.format_exc()
            print(f"🔥 ERROR: {error_detalle}")  # DEBUG
            messages.error(self.request, f'❌ Error al guardar: {str(e)}')
            return self.render_to_response(self.get_context_data(form=form))

    def form_invalid(self, form):
        print(f"❌ form_invalid() llamado - Errores: {form.errors}")  # DEBUG
        return super().form_invalid(form)
    

class PedidoDetailView(DetailView):
    """Vista para ver los detalles de un pedido"""
    model = Pedido
    template_name = 'pedidos/pedido_detail.html'
    context_object_name = 'pedido'