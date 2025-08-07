from django.http import HttpResponse 

# Create your views here.

def hello(request, nome, idade):
    return HttpResponse("<h1>Hello {} de {} anos de idade!</h1>".format(nome, idade))