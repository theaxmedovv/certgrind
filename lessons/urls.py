from django.urls import path

from . import views

app_name = "lessons"
FRONTEND = {"course": "frontend"}

urlpatterns = [
    # o'quvchi kabineti (o'qituvchi ham ko'ra oladi — o'qituvchi paneli ramkasida)
    path("darslar/", views.index, name="index"),
    path("darslar/<slug:slug>/", views.detail, name="detail"),
    path("darslar/<slug:slug>/tugatdim/", views.complete, name="complete"),
    # Frontend: HTML va CSS darslari — xuddi shu sahifalar, boshqa kurs
    path("frontend/", views.index, FRONTEND, name="frontend_index"),
    path("frontend/<slug:slug>/", views.detail, FRONTEND, name="frontend_detail"),
    path("frontend/<slug:slug>/tugatdim/", views.complete, FRONTEND, name="frontend_complete"),
    # o'qituvchi paneli
    path("panel/darslar/", views.panel, name="panel"),
    path("panel/frontend/", views.panel, FRONTEND, name="frontend_panel"),
]
