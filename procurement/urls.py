from django.urls import path
from . import views

app_name = 'procurement'

urlpatterns = [
    path('', views.ProcurementRequestListView.as_view(), name='list'),
    path('<int:pk>/', views.ProcurementRequestDetailView.as_view(), name='detail'),
    path('create/', views.ProcurementRequestCreateView.as_view(), name='create'),
]
