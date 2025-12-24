from django.shortcuts import render
from django.http import HttpResponse


def tasklist(request):
    return HttpResponse('To_Do_List')


# Create your views here.
