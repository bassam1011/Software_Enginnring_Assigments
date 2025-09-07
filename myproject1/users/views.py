from django.shortcuts import render
from .models import Login
from .form import LoginForm


def index(request):
    return render(request,'pages/index.html')



def about(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')


        Login.objects.create(username=username, password=password)
    

    form = LoginForm()
    return render(request,'pages/form.html',{'lf':form})
    