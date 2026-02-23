"""
URL configuration for swiggy project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from instamart.views import vegetables
from food.views import meat
from food.views import rice
from instamart.views import stationary
from instamart.views import fruits

urlpatterns = [
    path('admin/', admin.site.urls),
    path('vegetables/',vegetables,name='vegetables'),
    path('meat/',meat,name='meat'),
    path('rice/',rice,name='rice'),
    path('stationary/',stationary,name='stationary'),
    path('fruits/',fruits,name='fruits'),

]
