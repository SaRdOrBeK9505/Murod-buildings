from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DetailView
from django.db.models import Q, Count, Sum
from django.urls import reverse_lazy
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import Tender, TenderDocument, Bid, BidDocument
from .forms import TenderForm, BidForm


class TenderListView(LoginRequiredMixin, ListView):
    model = Tender
    template_name = 'tenders/tender_list.html'
    context_object_name = 'tenders'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Tender.objects.all()
        
        # Qidiruv
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(location__icontains=search)
            )
        
        # Filtrlar
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        project_type = self.request.GET.get('project_type')
        if project_type:
            queryset = queryset.filter(project_type=project_type)
        
        # Faqat e'lon qilingan tenderlarni ko'rsatish (yetkazib beruvchilar uchun)
        if self.request.user.role == 'supplier':
            queryset = queryset.filter(status='published')
        
        return queryset.order_by('-created_at')


class TenderDetailView(LoginRequiredMixin, DetailView):
    model = Tender
    template_name = 'tenders/tender_detail.html'
    context_object_name = 'tender'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tender = self.get_object()
        
        # Takliflar
        if self.request.user.role in ['admin', 'manager', 'procurement_officer']:
            context['bids'] = tender.bids.all()
        
        # Foydalanuvchi taklifi
        if self.request.user.role == 'supplier':
            context['user_bid'] = tender.bids.filter(supplier=self.request.user).first()
        
        # Hujjatlar
        context['documents'] = tender.documents.all()
        
        return context


class TenderCreateView(LoginRequiredMixin, CreateView):
    model = Tender
    form_class = TenderForm
    template_name = 'tenders/tender_form.html'
    success_url = reverse_lazy('tenders:list')
    
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, 'Tender muvaffaqiyatli yaratildi!')
        return super().form_valid(form)
    
    def dispatch(self, request, *args, **kwargs):
        if request.user.role not in ['admin', 'manager']:
            messages.error(request, 'Sizda tender yaratish huquqi yo\'q')
            return redirect('tenders:list')
        return super().dispatch(request, *args, **kwargs)


class TenderUpdateView(LoginRequiredMixin, UpdateView):
    model = Tender
    form_class = TenderForm
    template_name = 'tenders/tender_form.html'
    success_url = reverse_lazy('tenders:list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Tender muvaffaqiyatli yangilandi!')
        return super().form_valid(form)
    
    def dispatch(self, request, *args, **kwargs):
        if request.user.role not in ['admin', 'manager']:
            messages.error(request, 'Sizda tender tahrirlash huquqi yo\'q')
            return redirect('tenders:list')
        return super().dispatch(request, *args, **kwargs)


@login_required
def publish_tender(request, pk):
    tender = get_object_or_404(Tender, pk=pk)
    
    if request.user.role not in ['admin', 'manager']:
        messages.error(request, 'Sizda tender e\'lon qilish huquqi yo\'q')
        return redirect('tenders:detail', pk=pk)
    
    tender.status = 'published'
    tender.save()
    
    messages.success(request, 'Tender muvaffaqiyatli e\'lon qilindi!')
    return redirect('tenders:detail', pk=pk)


@login_required
def close_tender(request, pk):
    tender = get_object_or_404(Tender, pk=pk)
    
    if request.user.role not in ['admin', 'manager']:
        messages.error(request, 'Sizda tender yopish huquqi yo\'q')
        return redirect('tenders:detail', pk=pk)
    
    tender.status = 'closed'
    tender.save()
    
    messages.success(request, 'Tender muvaffaqiyatli yopildi!')
    return redirect('tenders:detail', pk=pk)


class BidCreateView(LoginRequiredMixin, CreateView):
    model = Bid
    form_class = BidForm
    template_name = 'bids/bid_form.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tender'] = get_object_or_404(Tender, pk=self.kwargs['tender_pk'])
        return context
    
    def form_valid(self, form):
        tender = get_object_or_404(Tender, pk=self.kwargs['tender_pk'])
        
        # Taklif allaqachon yuborilganmi
        if Bid.objects.filter(tender=tender, supplier=self.request.user).exists():
            messages.error(self.request, 'Siz allaqachon bu tenderga taklif yuborgansiz!')
            return redirect('tenders:detail', pk=tender.pk)
        
        form.instance.tender = tender
        form.instance.supplier = self.request.user
        messages.success(self.request, 'Taklif muvaffaqiyatli yuborildi!')
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('tenders:detail', kwargs={'pk': self.kwargs['tender_pk']})
    
    def dispatch(self, request, *args, **kwargs):
        tender = get_object_or_404(Tender, pk=self.kwargs['tender_pk'])
        if request.user.role != 'supplier' or tender.status != 'published':
            messages.error(request, 'Siz bu tenderga taklif yubora olmaysiz!')
            return redirect('tenders:detail', pk=tender.pk)
        return super().dispatch(request, *args, **kwargs)


@login_required
def approve_bid(request, pk):
    bid = get_object_or_404(Bid, pk=pk)
    
    if request.user.role not in ['admin', 'manager']:
        messages.error(request, 'Sizda taklifni tasdiqlash huquqi yo\'q')
        return redirect('tenders:detail', pk=bid.tender.pk)
    
    bid.status = 'accepted'
    bid.save()
    
    # Tender holatini o'zgartirish
    bid.tender.status = 'awarded'
    bid.tender.save()
    
    messages.success(request, 'Taklif muvaffaqiyatli tasdiqlandi!')
    return redirect('tenders:detail', pk=bid.tender.pk)


@login_required
def reject_bid(request, pk):
    bid = get_object_or_404(Bid, pk=pk)
    
    if request.user.role not in ['admin', 'manager']:
        messages.error(request, 'Sizda taklifni rad etish huquqi yo\'q')
        return redirect('tenders:detail', pk=bid.tender.pk)
    
    bid.status = 'rejected'
    bid.save()
    
    messages.success(request, 'Taklif rad etildi!')
    return redirect('tenders:detail', pk=bid.tender.pk)
