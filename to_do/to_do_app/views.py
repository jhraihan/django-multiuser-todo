
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from .models import ToDo
from django.contrib.auth import authenticate, login, logout
from . import models
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required(login_url='/login')
def home(request):
    return render(request, 'signup.html')


def signupViews(request):

    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        email = request.POST.get('email')
        pwd = request.POST.get('pwd')

        print(fnm,email,pwd)
        my_user = User.objects.create_user(fnm,email,pwd)
        my_user.save()
        return redirect('/login')
    return render(request,'signup.html')

def loginViews(request):

    if request.method == 'POST':
        fnm = request.POST.get('fnm')
        pwd = request.POST.get('pwd')
        print(fnm,pwd)
        user = authenticate(request, username=fnm, password=pwd)
        if user is not None:
            login(request, user)
            return redirect('/todopage')
        else:
            return redirect('/login')
            
    return render(request,'login.html')


@login_required(login_url='/login')
def todoViews(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        print(title)
        obj = models.ToDo(title=title, user=request.user)
        obj.save()
        res = models.ToDo.objects.filter(user=request.user).order_by('-date')
        return redirect('/todopage',{'res':res})
    res = models.ToDo.objects.filter(user=request.user).order_by('-date')
    return render(request,'todo.html',{'res':res})


@login_required(login_url='/login')
def edit_todo(request,srno):
    if request.method == 'POST':
        title = request.POST.get('title')
        print(title)
        obj = models.ToDo.objects.get(srno=srno)
        obj.title = title
        obj.save()
        return redirect('/todopage')

    obj = models.ToDo.objects.get(srno=srno)
    return render(request, 'edit_todo.html', {'obj': obj})


@login_required(login_url='/login')
def delete_todo(request,srno):
    print(srno)
    obj=models.ToDo.objects.get(srno=srno)
    obj.delete()
    return redirect('/todopage')


def signout(request):
    logout(request)
    return redirect('/login')
