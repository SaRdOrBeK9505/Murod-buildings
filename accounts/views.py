from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import CustomUserCreationForm, UserProfileForm
from .models import User, UserProfile


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, 'Tizimga muvaffaqiyatli kirdingiz!')
                return redirect('dashboard:home')
            else:
                messages.error(request, 'Foydalanuvchi nomi yoki parol noto\'g\'ri')
        else:
            messages.error(request, 'Formani to\'g\'ri to\'ldiring')
    else:
        form = AuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})


class SignUpView(CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = 'accounts/signup.html'
    success_url = reverse_lazy('accounts:login')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Ro\'yxatdan muvaffaqiyatli o\'tdingiz! Endi tizimga kiring.')
        return response


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Tizimdan muvaffaqiyatli chiqdingiz!')
    return redirect('accounts:login')


@login_required
def profile_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profil ma\'lumotlari yangilandi!')
            return redirect('accounts:profile')
    else:
        form = UserProfileForm(instance=profile)
    
    return render(request, 'accounts/profile.html', {'form': form, 'profile': profile})


@login_required
def dashboard_redirect(request):
    user = request.user
    
    if user.role in ['admin', 'manager']:
        return redirect('dashboard:home')
    elif user.role == 'procurement_officer':
        return redirect('dashboard:home')
    elif user.role == 'supplier':
        return redirect('dashboard:home')
    else:
        return redirect('dashboard:home')
