from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def First(self):
    return HttpResponse("hello this is first api")

def Second(self):
    return HttpResponse("hello this is second api")

def Third(self):
    return HttpResponse("hello this is third api")

def Fourth(self):
    return HttpResponse("hello this is fourth api")

def Fifth(self):
    return HttpResponse("hello this is fifth api")