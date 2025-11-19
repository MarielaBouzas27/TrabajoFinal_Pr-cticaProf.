from django.urls import path
from . import views

app_name = 'clientes'

urlpatterns = [
    path('', views.ClienteListView.as_view(), name='list'),
    path('nuevo/', views.ClienteCreateView.as_view(), name='create'),
    path('editar/<int:pk>/', views.ClienteUpdateView.as_view(), name='update'),
    path('eliminar/<int:pk>/', views.ClienteDeleteView.as_view(), name='delete'),
]