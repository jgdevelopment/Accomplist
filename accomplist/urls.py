from django.conf.urls import include, url

from django.contrib import admin
admin.autodiscover()

from accounts import urls as accounts_urls
from projects import urls as projects_urls, views as projects_views
from accounts import views as accounts_views
from main import urls as main_urls

urlpatterns = [
    url(r'^admin/', include(admin.site.urls)),
    url(r'^accounts/', include(accounts_urls)),
    url(r'^projects/', include(projects_urls)),
    url(r'^task/(?P<id>[0-9]+)', projects_views.view_task),
    url(r'^completetask/', projects_views.complete_task),
    url(r'^setup/', accounts_views.setup),
    url(r'^addlink/', projects_views.add_link),
    url(r'^', include(main_urls)),
]
