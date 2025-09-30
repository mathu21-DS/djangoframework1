#from django.http import HttpResponse 
from django.shortcuts import render

def homepage(request):
    # return HttpResponse("Hello World! I'm Home.")
    return render(request, 'home.html')               # linked in the setting.py by in the Templates variable list in the dictionary key DIRS has been added 'template in the list value.
    
def about(request):
    # return HttpResponse("My About page.")
    return render(request, 'about.html')