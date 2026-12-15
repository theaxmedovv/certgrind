from django.urls import path

from . import views

app_name = "journal"

urlpatterns = [
    path("", views.index, name="index"),
    path("<int:pk>/", views.sheet, name="sheet"),
    path("<int:pk>/saqlash/", views.save, name="save"),
]
