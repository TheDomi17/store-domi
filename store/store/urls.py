from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from storeProducts.views import index

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('',include('storeProducts.urls'), name='products'),
    path('users/',include('users.urls'), name='users'),
]