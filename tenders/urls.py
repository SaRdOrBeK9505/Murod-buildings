from django.urls import path
from . import views

app_name = 'tenders'

urlpatterns = [
    path('', views.TenderListView.as_view(), name='list'),
    path('<int:pk>/', views.TenderDetailView.as_view(), name='detail'),
    path('create/', views.TenderCreateView.as_view(), name='create'),
    path('<int:pk>/edit/', views.TenderUpdateView.as_view(), name='update'),
    path('<int:pk>/publish/', views.publish_tender, name='publish'),
    path('<int:pk>/close/', views.close_tender, name='close'),
    path('<int:tender_pk>/bid/', views.BidCreateView.as_view(), name='bid_create'),
    path('bid/<int:pk>/approve/', views.approve_bid, name='bid_approve'),
    path('bid/<int:pk>/reject/', views.reject_bid, name='bid_reject'),
]
