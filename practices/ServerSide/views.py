from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def server(response):
    return HttpResponse("the server is Runing using Djongo")
