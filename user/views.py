from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import User

# Create your views here.

def login_view(request):
    error=None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            # 🔀 ROLE-BASED REDIRECT
            if user.is_staff:
                return redirect('/admin-panel/home/')
            else:
                return redirect('/user/home/')

        error="Inavid user name or password"

    return render(request, 'login.html',{'error':error})


@login_required
def user_home(request):
    return render(request, 'user_home.html')






def user_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return HttpResponse('Username already exists')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('/login/')

    return render(request, 'user_register.html')


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            return HttpResponse('Access denied: Admins only')
        return view_func(request, *args, **kwargs)
    return wrapper

@login_required
@admin_required
def admin_home(request):
    return render(request, 'admin_home.html')



def logout_view(request):
    logout(request)
    return redirect('/login/')



@login_required
@admin_required
def user_list(request):
    users = User.objects.filter(is_staff=False)
    return render(request, 'user_list.html', {'users': users})


@login_required
@admin_required
def add_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return HttpResponse('Username already exists')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('/admin-panel/users/')

    return render(request, 'add_user.html')


@login_required
@admin_required
def edit_user(request, id):
    user_obj = User.objects.get(id=id)

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')

        if User.objects.exclude(id=id).filter(username=username).exists():
            return HttpResponse('Username already exists')
        
        if User.objects.exclude(id=id).filter(email=email).exists():
            return HttpResponse('Email already exists')

        user_obj.username = username
        user_obj.email = email
        user_obj.save()
        return redirect('/admin-panel/users/')

    return render(request, 'edit_user.html', {'user': user_obj})



@login_required
@admin_required
def delete_user(request, id):
    user = User.objects.get(id=id)
    user.delete()
    return redirect('/admin-panel/users/')

