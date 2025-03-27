from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
            # ----------------  SERVICE ----------------------------

                  path('direction/', views.direction, name='direction'),
                  path('addDirection/', views.addDirection, name='addDirection'),
                  path('listDirection/', views.listDirection, name='listDirection'),
                  path('detailDirection/<str:pk>/', views.detailDirection, name='detailDirection'),
                  path('updateDirection/<str:pk>/', views.updateDirection, name='updateDirection'),
                  path('deleteDirection/<str:pk>/', views.deleteDirection, name='deleteDirection'),


                  path('creer_demande/', views.creer_demande, name='creer_demande'),
                  path('demande_list/', views.demande_list, name='demande_list'),

                  path('list_demande', views.list_demande, name='list_demande'),

#                  path('demandeur/', views.demandeur, name='demandeur'),
                  path('repondant/', views.repondant, name='repondant'),

                  path('demande_detail/<str:pk>/', views.demande_detail, name='demande_detail'),
                  path('demande_update/<str:pk>/', views.demande_update, name='demande_update'),

                  path('answer_demande/<str:pk>/', views.answer_demande, name='answer_demande'),
                  path('list_reponses/', views.list_reponses, name='list_reponses'),
                  path('detail_reponse/<str:pk>/', views.detail_reponse, name='detail_reponse'),

                  path('attente_list/', views.attente_list, name='attente_list'),
                  path('valide_list/', views.valide_list, name='valide_list'),
                  path('encours_list/', views.encours_list, name='encours_list'),
                  path('rejete_list/', views.rejete_list, name='rejete_list'),
                  path('cloture_list/', views.cloture_list, name='cloture_list'),


                  ] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT, )
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT, )
