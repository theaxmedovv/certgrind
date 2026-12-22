from django.contrib import admin

from .models import LessonProgress


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "lesson", "completed_at", "quiz_correct", "quiz_total", "seen_at")
    list_filter = ("course", "lesson", "student__school_class")
    search_fields = ("student__first_name", "student__last_name", "lesson")
    raw_id_fields = ("student",)
