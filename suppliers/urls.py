from django.urls import path
from . import views

app_name = 'suppliers'

urlpatterns = [
    path('', views.SupplierListView.as_view(), name='list'),
    path('<int:pk>/', views.SupplierDetailView.as_view(), name='detail'),
]
