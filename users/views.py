from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.views import View
from users.forms import LoginForm, RegisterForm


class LoginView(View):
    def get(self,request):
        form = LoginForm()
        return render(request,'user/login.html',{'form':form})
    def post(self,request):
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
        return render(request,'user/login.html',{'form':form})
class RegisterView(View):
    def get(self,request):
        form = RegisterForm()
        return render(request,'user/register.html',{'form':form})
    def post(self,request):
        form = RegisterForm()
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
        return render(request,'user/register.html',{'form':form})
