from django.conf.urls.static import static
from django.conf import settings
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
                  path('admin/', admin.site.urls),

                  path('', include('users.urls')),
                  path('provider/', include('provider.urls')),
                  path('contact/', include('contact.urls')),
                  path('product/', include('product.urls')),
                  #path('demande/', include('demande.urls')),

                  #path('smsapp/', include('smsapp.urls')),

                  #    path('notifications/', include('notifications.urls')),
                  #path('messaging/', include('messaging.urls')),

                  ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)