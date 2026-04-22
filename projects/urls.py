from django.conf.urls import url

from projects import views

urlpatterns = [
    url(r'^create/', views.create_project, name='create_project'),
    url(r'view/(?P<slug>[\w-]+)', views.view_project, name='view_project'),
    url(r'^addtask/', views.add_task, name='add_task'),
    url(r'^gettasks/', views.get_tasks, name='get_tasks'),
]
