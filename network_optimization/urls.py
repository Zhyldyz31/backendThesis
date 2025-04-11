"""
URL configuration for network_optimization project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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

from algorithm_logic.views import kruskal_receive_matrix, kruskal_test_view, prim_post



urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/kruskal', kruskal_test_view) ,
    path('api/kruskal_post', kruskal_receive_matrix),
    path('api/prim_post', prim_post), 
]
