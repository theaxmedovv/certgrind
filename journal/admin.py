from django.contrib import admin

from .models import DayGrade


@admin.register(DayGrade)
class DayGradeAdmin(admin.ModelAdmin):
    list_display = ("student", "date", *DayGrade.CRITERIA, "note")
    list_filter = ("date", "student__school_class")
    search_fields = ("student__first_name", "student__last_name")
    raw_id_fields = ("student",)
