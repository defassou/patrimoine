from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [

                  # ----------------  FOURNISSEUR ----------------------------

                  path('', views.provider, name='provider'),
                  path('addProvider/', views.addProvider, name='addProvider'),
                  path('listProvider/', views.listProvider, name='listProvider'),
                  path('detailProvider/<str:pk>/', views.detailProvider, name='detailProvider'),
                  path('updateProvider/<str:pk>/', views.updateProvider, name='updateProvider'),
                  path('deleteProvider/<str:pk>/', views.deleteProvider, name='deleteProvider'),


                  ] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT, )
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT, )
