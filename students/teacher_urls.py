from django.urls import path

from . import teacher_views as tv

urlpatterns = [
    path("oquvchilar/", tv.student_list, name="student_list"),
    path("oquvchilar/<int:pk>/", tv.student_detail, name="student_detail"),
    path("oquvchilar/<int:pk>/saqlash/", tv.student_update, name="student_update"),
    path("oquvchilar/<int:pk>/login/", tv.student_set_username, name="student_set_username"),
    path("oquvchilar/<int:pk>/kod/", tv.student_set_code, name="student_set_code"),
    path("oquvchilar/<int:pk>/qaror/", tv.student_decide, name="student_decide"),
    path("oquvchilar/<int:pk>/ochirish/", tv.student_delete, name="student_delete"),
    path("oquvchilar/<int:pk>/urinish/<str:kind>/<int:apk>/", tv.student_attempt_detail, name="student_attempt_teacher"),
    path("sinf-tahlili/", tv.class_analysis, name="class_analysis"),
    path("sinflar/<int:pk>/sozlama/", tv.class_settings, name="class_settings"),
    path("sinflar/<int:pk>/mashq/", tv.class_practice, name="class_practice"),
]
