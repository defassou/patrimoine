from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from users.views import home, register,dimg, acheteur, livreur, financier , demandeur, fournisseur, producteur

urlpatterns = [

    path('', home, name='home'),
    path('register', register, name='register'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('dimg', dimg, name='dimg'),
    path('fournisseur', fournisseur, name='fournisseur'),
    path('producteur', producteur, name='producteur'),
    path('acheteur', acheteur, name='acheteur'),
    path('livreur', livreur, name='livreur'),
    path('financier', financier, name='financier'),
    path('demandeur', demandeur, name='demandeur'),

    #path('receive_box/', views.receive_box, name='receive_box'),
    #path('send_box/', views.send_box, name='send_box'),

    path('logout', views.logoutUser, name='logout'),

    path('user_list/', views.user_list, name='user_list'),
    path('user_detail/<int:pk>/', views.user_detail, name='user_detail'),
    path('user_steps/', views.user_steps, name='user_steps'),
    path('redirection/', views.redirect_after_login, name='redirect_after_login'),

    ]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT, )
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT, )
