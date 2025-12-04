from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request,'index.html',context={"article": {"date": "27.11.2025","title": "бла бла","author": "Arseniy"}})


def about(request):
    return render(request, 'about.html')

def about_view(request):
    return render(request, "about.html")

def contact_view(request):
    return render(request, "contact.html")