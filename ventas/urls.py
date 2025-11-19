from django.urls import path
from . import views

app_name = 'ventas'

urlpatterns = [
    path('', views.VentaListView.as_view(), name='list'),
    path('nueva/', views.VentaCreateView.as_view(), name='create'),
    path('<int:pk>/', views.VentaDetailView.as_view(), name='detail'),
]