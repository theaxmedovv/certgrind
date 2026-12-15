from django.db import models


class Mark(models.IntegerChoices):
    """Baho rangi. Qiymati — ball: Yashil=2, Sariq=1, Qizil=0."""

    GREEN = 2, "Yashil"
    YELLOW = 1, "Sariq"
    RED = 0, "Qizil"

    @property
    def css(self):
        return {2: "is-g", 1: "is-y", 0: "is-r"}[self.value]


def overall_mark(marks):
    """Umumiy natija: 4 ta bahoning o'rtachasi 1,5 va undan yuqori — Yashil, 0,6 dan past — Qizil, qolgani — Sariq.

    Baholarning hammasi qo'yilmaguncha natija yo'q (None).
    """
    marks = list(marks)
    if not marks or any(m is None for m in marks):
        return None
    average = sum(marks) / len(marks)
    if average >= 1.5:
        return Mark.GREEN
    if average < 0.6:
        return Mark.RED
    return Mark.YELLOW


def _mark_field(label):
    return models.PositiveSmallIntegerField(label, choices=Mark.choices, null=True, blank=True)


class DayGrade(models.Model):
    """O'quvchining bir kunlik bahosi: baholash jadvalidagi bitta qator."""

    CRITERIA = ("behavior", "attendance", "homework", "handwriting")

    student = models.ForeignKey(
        "students.Student", on_delete=models.CASCADE, related_name="day_grades", verbose_name="O'quvchi"
    )
    date = models.DateField("Sana")
    behavior = _mark_field("Hulq baholash")
    attendance = _mark_field("Qatnashish")
    homework = _mark_field("Vazifa")
    handwriting = _mark_field("Husni hat")
    note = models.CharField("Izoh", max_length=300, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Kunlik baho"
        verbose_name_plural = "Kunlik baholar"
        constraints = [models.UniqueConstraint(fields=["student", "date"], name="uniq_day_grade")]

    def __str__(self):
        return f"{self.student} · {self.date:%d.%m.%Y}"

    @property
    def overall(self):
        return overall_mark(getattr(self, f) for f in self.CRITERIA)
