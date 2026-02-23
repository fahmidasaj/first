from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def vegetables(request):
    return HttpResponse('<h2><marquee>carrot, cauliflower,onion</marquee></h2>')
def stationary(request):
    return HttpResponse('<h2><marquee>pen, pencil,eraser</marquee></h2>')
def fruits(request):
    return HttpResponse('<h1>1.apple<br>2.orange<br>3.grapes</h1>')