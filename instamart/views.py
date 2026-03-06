from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def IceCream(request):
    return HttpResponse('<h1><marquee>  ButterScotch flavour Icecreams  tastes too good. </marquee></h1>')

def Namkeen(request):
    return HttpResponse('<h1><marquee> Uncle Chips is the OG in the section of wafers. </marquee></h1>')

def ColdDrinks(request):
    return HttpResponse('<h1><marquee> Campa-Cola is the cheapest  in the section of coldrinks.  </marquee></h1>')