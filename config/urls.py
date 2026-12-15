from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("panel/", include("rooms.urls")),
    path("panel/", include("questions.urls")),
    path("panel/", include("stats.urls")),
    path("panel/", include("students.teacher_urls")),
    path("panel/baholash/", include("journal.urls")),
    # PCEP: o'quvchi qismi /pcep/..., o'qituvchi qismi /panel/pcep/... (pcep/urls.py)
    path("", include("pcep.urls")),
    # Python darslari: o'quvchi /darslar/..., o'qituvchi /panel/darslar/ (lessons/urls.py)
    path("", include("lessons.urls")),
    path("", include("students.urls")),
    path("", include("quiz.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
