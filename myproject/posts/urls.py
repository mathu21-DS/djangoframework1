from django.urls import path
from . import views                     # the . is the folder we are in and then import views.py file

urlpatterns = [
    path('',views.posts_list),            # This connect the views.homepage to the function homepage in views.py and is being connected by the from . import views 
]