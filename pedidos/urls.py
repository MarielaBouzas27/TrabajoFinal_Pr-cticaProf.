from django.urls import path
from . import views

urlpatterns = [
    path('', views.PedidoListView.as_view(), name='pedido_list'),
    path('nuevo/', views.PedidoCreateView.as_view(), name='pedido_create'),    
    path('<int:pk>/', views.PedidoDetailView.as_view(), name='pedido_detail'),
]