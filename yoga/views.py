from django.shortcuts import render

# Create your views here.
def index(request):
    return render (request,"index.html")

def about(request):
    return render (request,"about.html")

def contact(request):
    return render (request,"contact.html")

def classes(request):
    return render (request,"classes.html")    

def pricing(request):
    return render (request,"pricing.html")

def yoga(request):
    return render (request,"yoga.html")   
