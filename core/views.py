from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta
from tenders.models import Tender, Bid
from procurement.models import ProcurementRequest
from suppliers.models import Supplier
from core.models import Notification


@login_required
def dashboard_view(request):
    user = request.user
    context = {
        'user': user,
    }
    
    if user.role in ['admin', 'manager']:
        # Admin/Manager dashboard
        context.update({
            'total_tenders': Tender.objects.count(),
            'active_tenders': Tender.objects.filter(status='published').count(),
            'total_bids': Bid.objects.count(),
            'pending_bids': Bid.objects.filter(status='pending').count(),
            'total_procurements': ProcurementRequest.objects.count(),
            'recent_tenders': Tender.objects.order_by('-created_at')[:5],
            'recent_bids': Bid.objects.order_by('-created_at')[:5],
        })
        return render(request, 'dashboard/admin_dashboard.html', context)
    
    elif user.role == 'procurement_officer':
        # Xarid bo'limi dashboard
        context.update({
            'my_procurements': ProcurementRequest.objects.filter(requested_by=user).count(),
            'pending_procurements': ProcurementRequest.objects.filter(
                requested_by=user, status='submitted'
            ).count(),
            'recent_procurements': ProcurementRequest.objects.filter(
                requested_by=user
            ).order_by('-created_at')[:5],
        })
        return render(request, 'dashboard/procurement_dashboard.html', context)
    
    elif user.role == 'supplier':
        # Yetkazib beruvchi dashboard
        context.update({
            'my_bids': Bid.objects.filter(supplier=user).count(),
            'pending_bids': Bid.objects.filter(supplier=user, status='pending').count(),
            'accepted_bids': Bid.objects.filter(supplier=user, status='accepted').count(),
            'available_tenders': Tender.objects.filter(status='published').count(),
            'my_bids_list': Bid.objects.filter(supplier=user).order_by('-created_at')[:5],
            'available_tenders_list': Tender.objects.filter(status='published').order_by('-created_at')[:5],
        })
        return render(request, 'dashboard/supplier_dashboard.html', context)
    
    else:
        return render(request, 'dashboard/default_dashboard.html', context)


@login_required
def notifications_view(request):
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    
    # Bildirishnomalarni o'qilgan deb belgilash
    notifications.filter(is_read=False).update(is_read=True)
    
    return render(request, 'dashboard/notifications.html', {
        'notifications': notifications
    })
