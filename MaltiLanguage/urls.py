from django.conf.urls.i18n import i18n_patterns
from django.urls import path, include


urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')),

]
urlpatterns += i18n_patterns(path('' , include('apps.urls')))
