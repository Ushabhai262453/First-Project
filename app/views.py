from django.shortcuts import render

# Create your views here.
def homepage(request):
    return render(request,"home.html")

def anotherpage(request):
    return render(request,"anotherpage.html")