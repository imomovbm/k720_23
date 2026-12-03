from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.db.models import Q
from .models import UserProfile


def login_view(request):
    xato = ''
    if request.method == 'POST':
        user = authenticate(request,
                            username=request.POST.get('username'),
                            password=request.POST.get('parol'))
        if user is not None:
            login(request, user)
            return redirect('user:profile')
        xato = 'Login yoki parol noto‘g‘ri'
    return render(request, 'user/login.html', {'xato': xato})
 
def logout_view(request):
    logout(request)
    return redirect('user:login')

def register(request):
    xato = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        if User.objects.filter(username=username).exists():
            xato = 'Bu foydalanuvchi nomi band'
        else:
            user = User.objects.create_user(
                username=username,
                password=request.POST.get('parol'),
                first_name=request.POST.get('ism'),
                last_name=request.POST.get('familya'))
            UserProfile.objects.create(
                user=user, phone=request.POST.get('telefon'))
            return redirect('user:index')
    return render(request, 'user/register.html', {'xato': xato})

def user_profile(request, username=None):
    if not request.user.is_authenticated:
        return redirect('user:login')
    kimdir = (
        get_object_or_404(User, username=username)
        if username is not None else request.user
    )
    return render(request, 'user/profile.html', {'user': kimdir})

def search(request):
    if not request.user.is_authenticated:
        return redirect('user:login')
    q = request.GET.get('q', '').strip()
    natija = []
    if q:
        natija = User.objects.filter(
            Q(username__icontains=q) |
            Q(first_name__icontains=q) |
            Q(last_name__icontains=q))
    return render(request, 'user/search.html', {'q': q, 'natija': natija})
