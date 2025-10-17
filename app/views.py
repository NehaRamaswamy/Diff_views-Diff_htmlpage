from django.shortcuts import render

# Create your views here.
def amzn(request):
    return render(request,'amzn.html')

def contain(request):
    return render(request,'contain.html')

def forms(request):
    return render(request,'forms.html')

def tables(request):
    return render(request,'tables.html')