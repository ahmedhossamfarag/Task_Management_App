from django.urls import path

from myapp import views

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("project/<str:project_id>/", views.project, name="project_detail"),
    path("task/<str:task_id>/", views.task, name="task_detail"),
    path("new-project/", views.project_form, name="project_new"),
    path("project/<str:project_id>/edit/", views.project_form, name="project_edit"),
    path("project/<str:project_id>/new-task/", views.task_form, name="task_new"),
    path("task/<str:task_id>/edit/", views.task_form, name="task_edit"),
    path("project/<str:project_id>/add-member/", views.add_member, name="project_member_add"),
    path("task/<str:task_id>/update-status/", views.update_status, name="task_update_status"),
    path("users/search/", views.search_users, name="search_users"),
]