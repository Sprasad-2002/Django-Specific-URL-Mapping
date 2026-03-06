from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Biriyani(request):
    return HttpResponse('<h1><marquee> Meghna,Nandhana Palace Biriyani is too good.🍛 </marquee></h1>')
def FriedRice(request):
    return HttpResponse('<h1><marquee>  Egg Fried rice is worse. </marquee></h1>')
def Sweets(request):
    return HttpResponse('<h1><marquee>  Rassagulla is originated from Odisha.🍭</marquee></h1>')