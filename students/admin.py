from django.contrib import admin

from .models import ClassPracticeSetting, PracticeAttempt, Student, StudentTopicStat


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "username", "school_class", "status", "created_at", "last_active_at")
    list_filter = ("status", "school_class")
    search_fields = ("first_name", "last_name", "username")
    exclude = ("code_hash",)  # login kodi hech qayerda ochiq ko'rsatilmaydi


admin.site.register(ClassPracticeSetting)
admin.site.register(PracticeAttempt)
admin.site.register(StudentTopicStat)
