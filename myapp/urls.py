from django.urls import path, include

from myapp import views

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("project/<str:project_id>/", views.project, name="project_detail"),
    path("task/<str:task_id>/", views.task, name="task_detail"),
    path("new-project/", views.project_form, name="project_new"),
    path("project/<str:project_id>/edit/", views.project_form, name="task_edit"),
    path("project/<str:project_id>/new-task/", views.task_form, name="task_new"),
    path("task/<str:task_id>/edit/", views.task_form, name="task_edit"),
]