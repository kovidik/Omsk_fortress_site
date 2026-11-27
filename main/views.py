from django.shortcuts import render

from django.shortcuts import render

def home(request):
    return render(request, 'main/home.html')

def history(request):
    return render(request, 'main/history.html')

def architecture(request):
    return render(request, 'main/architecture.html')

def functions(request):
    return render(request, 'main/functions.html')

def influence(request):
    return render(request, 'main/influence.html')