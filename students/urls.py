from django.urls import path

from . import practice_views as pv
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("hisob/kirish/", views.login_view, name="student_login"),
    path("hisob/chiqish/", views.logout_view, name="student_logout"),
    path("royxat/", views.register_page, name="student_register"),
    path("royxat/sinf/", views.register_class, name="register_class"),
    path("royxat/ism/", views.register_name, name="register_name"),
    path("royxat/yuborish/", views.register_submit, name="register_submit"),
    path("profil/", views.profile, name="student_profile"),
    path("profil/kod/", views.change_code, name="student_change_code"),
    path("profil/login/", views.change_username, name="student_change_username"),
    path("statistikam/", views.stats_page, name="student_stats"),
    path("hisob/urinish/<str:kind>/<int:pk>/", views.attempt_detail, name="student_attempt_detail"),
    path("mashq/", pv.index, name="practice"),
    path("mashq/boshlash/", pv.start, name="practice_start"),
    path("mashq/zaif/", pv.start_weak, name="practice_weak"),
    path("mashq/<int:pk>/", pv.play, name="practice_play"),
    path("mashq/<int:pk>/javob/", pv.answer, name="practice_answer"),
    path("mashq/<int:pk>/yakunlash/", pv.finish, name="practice_finish"),
    path("mashq/<int:pk>/natija/", pv.result, name="practice_result"),
    path("mashq/<int:pk>/qayta/", pv.retry, name="practice_retry"),
]
