from django.db import models


class LessonProgress(models.Model):
    """O'quvchining bitta darsdagi holati. Darslar matni fayllarda (lessons/content, lessons/html, lessons/css), shu sabab
    dars kurs va slug bilan saqlanadi."""

    class Course(models.TextChoices):
        PYTHON = "python", "Python"
        HTML = "html", "HTML"
        CSS = "css", "CSS"
        FRONTEND = "frontend", "Frontend (eski kurs, HTML va CSS ga bo'lingan)"

    student = models.ForeignKey("students.Student", on_delete=models.CASCADE, related_name="lesson_progress",
                                verbose_name="O'quvchi")
    course = models.CharField("Kurs", max_length=20, choices=Course.choices, default=Course.PYTHON)
    lesson = models.SlugField("Dars", max_length=80)
    opened_at = models.DateTimeField("Birinchi ochilgan", auto_now_add=True)
    seen_at = models.DateTimeField("Oxirgi marta ko'rilgan", auto_now=True)
    completed_at = models.DateTimeField("Tugatilgan", null=True, blank=True)
    quiz_correct = models.PositiveSmallIntegerField("Test: to'g'ri javoblar", default=0)
    quiz_total = models.PositiveSmallIntegerField("Test: savollar soni", default=0)

    class Meta:
        verbose_name = "Dars jarayoni"
        verbose_name_plural = "Darslar jarayoni"
        constraints = [models.UniqueConstraint(fields=["student", "course", "lesson"], name="uniq_lesson_progress")]

    def __str__(self):
        return f"{self.student} · {self.lesson}"

    @property
    def quiz_percent(self):
        return round(100 * self.quiz_correct / self.quiz_total) if self.quiz_total else None
