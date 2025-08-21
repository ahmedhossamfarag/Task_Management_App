from django.urls import path, include

from myapp import views

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
]