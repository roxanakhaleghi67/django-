from django.urls import path

from . import views

app_name = "board"

urlpatterns = [
    path("", views.index, name="index"),
    path("tasks/new/", views.create_task, name="create"),
    path("tasks/<int:pk>/advance/", views.advance_task, name="advance"),
    path("tasks/<int:pk>/delete/", views.delete_task, name="delete"),
    path("api/tasks/", views.api_tasks, name="api_tasks"),
]
