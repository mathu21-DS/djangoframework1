"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include 
from . import views                     # the . is the folder we are in and then import views.py file

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.homepage),                # This connect the views.homepage to the function homepage in views.py and is being connected by the from . import views 
    path('about/', views.about),
    path('posts/', include('posts.urls'))    # It teels to look into the posts app/folder and then into the urls.py file and connect the two urls.py files to each other.
]
