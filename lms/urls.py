"""
URL configuration for lms project.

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
from django.urls import path
from django.http import FileResponse
from django.conf import settings

from Lib_MS.views import *

def service_worker(request):
    return FileResponse(
        open(settings.BASE_DIR / "Lib_MS/static/pwa/service-worker.js", "rb"),
        content_type="application/javascript"
    )

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index),
    path('addbook_home/',addbook_home),
    path('add/',add),
    path('listbook_home/',listbook),
    path("deletebook/<int:id>/",deletebook, name='deletebook'),
    path('editbookhome/<int:id>/',editbookhome),
    path('update/<int:id>/',updatebook),
    path('searchbook_home/',searchbook),
    path('search/',searchbook_home),
    path('updatebook_home/',updatebook_home),
    path('login/',login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('signup/', signup_view, name='signup'),
    path("service-worker.js", service_worker),

]
