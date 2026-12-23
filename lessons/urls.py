from django.urls import path

from . import content, views

app_name = "lessons"

urlpatterns = [
    # o'quvchi kabineti (o'qituvchi ham ko'ra oladi — o'qituvchi paneli ramkasida)
    path("darslar/", views.index, name="index"),
    path("darslar/<slug:slug>/", views.detail, name="detail"),
    path("darslar/<slug:slug>/tugatdim/", views.complete, name="complete"),
    # o'qituvchi paneli
    path("panel/darslar/", views.panel, name="panel"),
]

# HTML va CSS kurslari — xuddi shu sahifalar, boshqa kurs: /html/, /html/<slug>/, /panel/html/ (CSS uchun /css/ ...)
for _c in content.WEB_COURSES:
    _kw, _p = {"course": _c.key}, _c.url_prefix
    urlpatterns += [
        path(f"{_c.key}/", views.index, _kw, name=f"{_p}index"),
        path(f"{_c.key}/<slug:slug>/", views.detail, _kw, name=f"{_p}detail"),
        path(f"{_c.key}/<slug:slug>/tugatdim/", views.complete, _kw, name=f"{_p}complete"),
        path(f"panel/{_c.key}/", views.panel, _kw, name=f"{_p}panel"),
    ]
