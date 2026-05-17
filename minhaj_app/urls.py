from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', ProductPage, name='product'),
    path('product/edit/<int:f_id>/', ProductEdit, name='Productedit'),
    path('product/delete/<int:f_id>/', ProductDelete, name='Productdelete'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
