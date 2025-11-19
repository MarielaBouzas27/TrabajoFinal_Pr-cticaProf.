from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    path('', views.ProductoListView.as_view(), name='list'),
    path('nuevo/', views.ProductoCreateView.as_view(), name='create'),
    path('editar/<int:pk>/', views.ProductoUpdateView.as_view(), name='update'),
    path('eliminar/<int:pk>/', views.ProductoDeleteView.as_view(), name='delete'),
]