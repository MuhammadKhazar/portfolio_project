from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def portfolio(request):
    # return HttpResponse('portfolio')
    return render(request, 'home/portfolio.html')
    

def contact(request):
    # return HttpResponse('contact')
    return render(request, 'home/contact.html')

def djangoProjects(request):
    # return HttpResponse('djangoPorjects')
    return render(request, 'home/django.html')

def tools(request):
    return render(request,'home/tools.html')

def blogs(request):
    return render(request, 'home/blogs.html')