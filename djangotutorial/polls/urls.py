from django.urls import path

from . import views

urlpatterns = [
    # everything after "polls/" is sent to the views.index function
    path("", views.index, name="index"),
]