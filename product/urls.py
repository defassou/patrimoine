from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views


urlpatterns = [
# ----------------  PAGE ACCUEIL ----------------------------

                  # ----------------  ENTREE ----------------------------
                  path('listAchat', views.listAchat, name='listAchat'),
                  path('addAchat/', views.addAchat, name='addAchat'),
                  path('detailAchat/<str:pk>/', views.detailAchat, name='detailAchat'),

                  # ----------------  SORTIE ----------------------------
                  path('addVente/', views.addVente, name='addVente'),
                  path('listVente/', views.listVente, name='listVente'),
                  path('detailVente/<str:pk>/', views.detailVente, name='detailVente'),

                  # ----------------  STOCK ----------------------------
                  path('listStock/', views.listStock, name='listStock'),

                  # ----------------  PRODUIT ----------------------------
                  path('product/', views.product, name='product'),
                  path('addProduct/', views.addProduct, name='addProduct'),
                  path('listProduct/', views.listProduct, name='listProduct'),
                  path('detailProduct/<str:pk>/', views.detailProduct, name='detailProduct'),

                  path('updateProduct/<str:pk>/', views.updateProduct, name='updateProduct'),
                  path('deleteProduct/<str:pk>/', views.deleteProduct, name='deleteProduct'),



                  ] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT, )
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT, )
