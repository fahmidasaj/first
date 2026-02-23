from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def meat(request):
    return HttpResponse('<h2>1.chicken</h2><h2><br>2.mutton</h2>')
def rice(request):
    return HttpResponse('<br><h2>-------------------------------</h2><br><h2>1.biriyani</h2><h2><br>2.fried rice</h2>')