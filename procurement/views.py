from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views.generic import ListView, CreateView, DetailView
from django.urls import reverse_lazy
from .models import ProcurementRequest, ProcurementItem, PurchaseOrder
from .forms import ProcurementRequestForm


class ProcurementRequestListView(LoginRequiredMixin, ListView):
    model = ProcurementRequest
    template_name = 'procurement/procurement_list.html'
    context_object_name = 'requests'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = ProcurementRequest.objects.all()
        
        if self.request.user.role == 'procurement_officer':
            queryset = queryset.filter(requested_by=self.request.user)
        elif self.request.user.role == 'supplier':
            # Yetkazib beruvchilar faqat tasdiqlangan so'rovlarni ko'radi
            queryset = queryset.filter(status='approved')
        
        return queryset.order_by('-created_at')


class ProcurementRequestDetailView(LoginRequiredMixin, DetailView):
    model = ProcurementRequest
    template_name = 'procurement/procurement_detail.html'
    context_object_name = 'proc_request'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['items'] = self.get_object().items.all()
        return context


class ProcurementRequestCreateView(LoginRequiredMixin, CreateView):
    model = ProcurementRequest
    form_class = ProcurementRequestForm
    template_name = 'procurement/procurement_form.html'
    success_url = reverse_lazy('procurement:list')
    
    def form_valid(self, form):
        form.instance.requested_by = self.request.user
        messages.success(self.request, 'Xarid so\'rovi muvaffaqiyatli yaratildi!')
        return super().form_valid(form)
    
    def dispatch(self, request, *args, **kwargs):
        if request.user.role not in ['admin', 'manager', 'procurement_officer']:
            messages.error(request, 'Sizda xarid so\'rovi yaratish huquqi yo\'q')
            return redirect('procurement:list')
        return super().dispatch(request, *args, **kwargs)
