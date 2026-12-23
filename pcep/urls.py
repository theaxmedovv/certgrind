"""PCEP yo'llari — loyihaning bir qismi, alohida sayt emas.

* O'quvchi qismi: /pcep/...       (o'quvchi kabinetining bir bo'limi, «Mashq», «Statistikam» kabi)
* O'qituvchi qismi: /panel/pcep/... (o'qituvchi panelining bir bo'limi, «Savollar», «Xonalar» kabi)

Hammasi bitta `pcep:` nomlar fazosida, shuning uchun `{% url 'pcep:...' %}` havolalari o'zgarmaydi.
"""
from django.urls import path, re_path

from . import lesson_views, manage_views, views

app_name = "pcep"
urlpatterns = [
    # ------------------------------------------------ o'quvchi (o'qituvchi ham sinab ko'rishi mumkin)
    path("pcep/", views.home, name="home"),
    path("pcep/start/<str:kind>/", views.start, name="start"),
    path("pcep/attempt/<int:attempt_id>/", views.attempt_view, name="attempt"),
    path("pcep/attempt/<int:attempt_id>/save/", views.save, name="save"),
    path("pcep/attempt/<int:attempt_id>/finish/", views.finish, name="finish"),
    path("pcep/attempt/<int:attempt_id>/result/", views.result, name="result"),
    path("pcep/attempt/<int:attempt_id>/review/", views.review, name="review"),
    path("pcep/attempt/<int:attempt_id>/retry/", views.retry_mistakes, name="retry"),
    path("pcep/stats/", views.stats, name="stats"),
    path("pcep/darsliklar/", lesson_views.lesson_list, name="lessons"),
    path("pcep/darsliklar/<slug:slug>/", lesson_views.lesson_detail, name="lesson"),
    # ------------------------------------------------ o'qituvchi paneli
    path("panel/pcep/", manage_views.overview, name="panel"),
    path("panel/pcep/savollar/", manage_views.question_list, name="manage"),
    path("panel/pcep/savollar/yordam/", manage_views.help_page, name="manage_help"),
    path("panel/pcep/savollar/yangi/", manage_views.question_new_choose, name="manage_new_choose"),
    path("panel/pcep/savollar/yangi/<str:qtype>/", manage_views.question_new, name="manage_new"),
    path("panel/pcep/savollar/korinish/", manage_views.preview, name="manage_preview"),
    path("panel/pcep/savollar/korinish/tekshirish/", manage_views.preview_check, name="manage_preview_check"),
    path("panel/pcep/savollar/<int:pk>/", manage_views.question_edit, name="manage_edit"),
    path("panel/pcep/savollar/<int:pk>/nusxa/", manage_views.question_copy, name="manage_copy"),
    path("panel/pcep/savollar/<int:pk>/ochirish/", manage_views.question_delete, name="manage_delete"),
    path("panel/pcep/savollar/import/", manage_views.import_page, name="manage_import"),
    path("panel/pcep/savollar/import/xatolar/<str:token>/", manage_views.import_errors_download, name="manage_import_errors"),
    path("panel/pcep/savollar/shablon/", manage_views.template_download, name="manage_template"),
    path("panel/pcep/savollar/eksport/", manage_views.export_download, name="manage_export"),
    path("panel/pcep/darsliklar/", lesson_views.manage, name="manage_lessons"),
    path("panel/pcep/darsliklar/holat/", lesson_views.manage_set, name="manage_lessons_set"),
    path("panel/pcep/modullar/", manage_views.modules_page, name="manage_modules"),
    path("panel/pcep/modullar/<int:pk>/nomi/", manage_views.module_rename, name="manage_module_rename"),
    path("panel/pcep/modullar/<int:pk>/ochirish/", manage_views.module_delete, name="manage_module_delete"),
    # ------------------------------------------------ eski manzillar (/pcep/manage/...) yangisiga yo'naltiriladi
    re_path(r"^pcep/manage/(?P<rest>.*)$", manage_views.legacy_redirect, name="manage_legacy"),
]
