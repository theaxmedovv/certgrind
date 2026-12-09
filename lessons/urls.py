from django.urls import path

from . import views

app_name = "lessons"

urlpatterns = [
    # o'quvchi kabineti (o'qituvchi ham ko'ra oladi — o'qituvchi paneli ramkasida)
    path("darslar/", views.index, name="index"),
    path("darslar/<slug:slug>/", views.detail, name="detail"),
    path("darslar/<slug:slug>/tugatdim/", views.complete, name="complete"),
    # o'qituvchi paneli
    path("panel/darslar/", views.panel, name="panel"),
]
