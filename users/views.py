from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views import View
from users.forms import LoginForm, RegisterForm


class LoginView(View):
    def get(self,request):
        form = LoginForm()
        return render(request,'registration/login.html',{'form':form})
    def post(self,request):
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
        return render(request,'registration/login.html',{'form':form})
class RegisterView(View):
    def get(self,request):
        form = RegisterForm()
        return render(request,'registration/register.html',{'form':form})
    def post(self,request):
        form = RegisterForm()
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
        return render(request,'registration/register.html',{'form':form})
# @login_required
class ProfileView(View):
    def get(self,request):
        return render(request,'registration/profile.html',{'user':request.user})
    def post(self,request):
        user = request.user
        user.email = request.POST.get('email')
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.save()
        return redirect('profile')