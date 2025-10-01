from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'pages/home.html')


def aboutus(request):
    return render(request, 'pages/aboutus.html')

def services(request):
    return render(request, 'pages/services.html')

def contact(request):
    return render(request, 'pages/contact.html')