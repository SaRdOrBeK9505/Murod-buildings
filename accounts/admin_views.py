from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from accounts.models import UserProfile
from suppliers.models import Supplier

User = get_user_model()

def is_admin(user):
    return user.role == 'admin'

def is_manager(user):
    return user.role in ['admin', 'manager']

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Admin uchun asosiy dashboard"""
    users = User.objects.all().order_by('-date_joined')
    
    # Qidiruv
    search = request.GET.get('search')
    if search:
        users = users.filter(
            Q(username__icontains=search) |
            Q(email__icontains=search) |
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search)
        )
    
    # Filtrlar
    role_filter = request.GET.get('role')
    if role_filter:
        users = users.filter(role=role_filter)
    
    # Pagination
    paginator = Paginator(users, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'users': page_obj,
        'page_obj': page_obj,
        'search': search,
        'role_filter': role_filter,
        'total_users': User.objects.count(),
        'admin_count': User.objects.filter(role='admin').count(),
        'manager_count': User.objects.filter(role='manager').count(),
        'procurement_count': User.objects.filter(role='procurement_officer').count(),
        'supplier_count': User.objects.filter(role='supplier').count(),
    }
    
    return render(request, 'admin/admin_dashboard.html', context)

@login_required
@user_passes_test(is_admin)
def change_user_role(request, user_id):
    """Foydalanuvchi rolini o'zgartirish"""
    user = get_object_or_404(User, pk=user_id)
    
    if request.method == 'POST':
        new_role = request.POST.get('role')
        if new_role in ['admin', 'manager', 'procurement_officer', 'supplier']:
            old_role = user.get_role_display()
            user.role = new_role
            user.save()
            
            # UserProfile yaratish agar supplier bo'lsa
            if new_role == 'supplier' and not hasattr(user, 'userprofile'):
                UserProfile.objects.create(user=user)
            
            messages.success(request, f"{user.username} roli {old_role} dan {user.get_role_display()} ga o'zgartirildi")
        else:
            messages.error(request, "Noto'g'rol tanlandi")
    
    return redirect('accounts:admin_dashboard')

@login_required
@user_passes_test(is_admin)
def delete_user(request, user_id):
    """Foydalanuvchini o'chirish"""
    user = get_object_or_404(User, pk=user_id)
    
    if user == request.user:
        messages.error(request, "O'zingizni o'chira olmaysiz")
    else:
        username = user.username
        user.delete()
        messages.success(request, f"{username} foydalanuvchisi o'chirildi")
    
    return redirect('accounts:admin_dashboard')

@login_required
@user_passes_test(is_manager)
def manage_suppliers(request):
    """Manager uchun supplierlarni boshqarish"""
    suppliers = Supplier.objects.all().order_by('-created_at')
    
    # Qidiruv
    search = request.GET.get('search')
    if search:
        suppliers = suppliers.filter(
            Q(company_name__icontains=search) |
            Q(director_name__icontains=search) |
            Q(tin__icontains=search)
        )
    
    # Filtrlar
    status_filter = request.GET.get('status')
    if status_filter == 'approved':
        suppliers = suppliers.filter(is_approved=True)
    elif status_filter == 'pending':
        suppliers = suppliers.filter(is_approved=False)
    
    # Pagination
    paginator = Paginator(suppliers, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'suppliers': page_obj,
        'page_obj': page_obj,
        'search': search,
        'status_filter': status_filter,
        'total_suppliers': Supplier.objects.count(),
        'approved_count': Supplier.objects.filter(is_approved=True).count(),
        'pending_count': Supplier.objects.filter(is_approved=False).count(),
    }
    
    return render(request, 'admin/manage_suppliers.html', context)

@login_required
@user_passes_test(is_manager)
def approve_supplier(request, supplier_id):
    """Supplierni tasdiqlash"""
    supplier = get_object_or_404(Supplier, pk=supplier_id)
    
    supplier.is_approved = True
    supplier.save()
    
    messages.success(request, f"{supplier.company_name} tasdiqlandi")
    return redirect('accounts:manage_suppliers')

@login_required
@user_passes_test(is_manager)
def reject_supplier(request, supplier_id):
    """Supplierni rad etish"""
    supplier = get_object_or_404(Supplier, pk=supplier_id)
    
    supplier.is_approved = False
    supplier.save()
    
    messages.warning(request, f"{supplier.company_name} rad etildi")
    return redirect('accounts:manage_suppliers')
