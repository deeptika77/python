from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',include('content.urls')), #home/ url ma gaye pachi content app ko urls.py file ma jane ra tyo urls.py file ma define gareko url haru lai access garna milne hunxa
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
