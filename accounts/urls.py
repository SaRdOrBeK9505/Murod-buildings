from django.urls import path
from . import views, admin_views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    
    # Admin URLs
    path('admin/dashboard/', admin_views.admin_dashboard, name='admin_dashboard'),
    path('admin/change-role/<int:user_id>/', admin_views.change_user_role, name='change_user_role'),
    path('admin/delete-user/<int:user_id>/', admin_views.delete_user, name='delete_user'),
    path('admin/manage-suppliers/', admin_views.manage_suppliers, name='manage_suppliers'),
    path('admin/approve-supplier/<int:supplier_id>/', admin_views.approve_supplier, name='approve_supplier'),
    path('admin/reject-supplier/<int:supplier_id>/', admin_views.reject_supplier, name='reject_supplier'),
]
