from django.db import models
from django.db.models import Q

from . import palette


class Student(models.Model):
    """O'quvchi hisobi: login va parol bilan kiradi. Parol ochiq saqlanmaydi: faqat HMAC xeshi (code_hash)."""

    class Status(models.TextChoices):
        PENDING = "pending", "Tasdiq kutmoqda"
        ACTIVE = "active", "Faol"

    first_name = models.CharField("Ism", max_length=60)
    last_name = models.CharField("Familiya", max_length=60)
    school_class = models.ForeignKey(
        "questions.SchoolClass", on_delete=models.PROTECT, related_name="students", verbose_name="Sinf"
    )
    # Kirish: login + parol. Login kichik harfda saqlanadi (students/logins.py).
    username = models.CharField("Login", max_length=30, unique=True)
    # Parol (shaxsiy kod) ochiq saqlanmaydi: faqat HMAC xeshi. Login bor, shuning uchun parol unikal bo'lishi shart emas.
    code_hash = models.CharField(max_length=64, editable=False)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.ACTIVE)
    created_at = models.DateTimeField(auto_now_add=True)
    last_active_at = models.DateTimeField("Oxirgi faollik", null=True, blank=True)

    class Meta:
        verbose_name = "O'quvchi hisobi"
        verbose_name_plural = "O'quvchi hisoblari"
        ordering = ["school_class__name", "last_name", "first_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.school_class})"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def color(self):
        return palette.color_for(self.id)

    @property
    def is_active(self):
        return self.status == self.Status.ACTIVE


class ClassPracticeSetting(models.Model):
    """Sinf uchun mashq testi sozlamasi. Qator yo'q bo'lsa: mashq yoqilgan, hamma mavzu ochiq."""

    school_class = models.OneToOneField(
        "questions.SchoolClass", on_delete=models.CASCADE, related_name="practice_setting"
    )
    practice_enabled = models.BooleanField("Mashq testi yoqilgan", default=True)
    topics_restricted = models.BooleanField(
        "Faqat tanlangan mavzular ochiq", default=False,
        help_text="O'chiq bo'lsa, savoli bor hamma mavzu ochiq hisoblanadi",
    )
    open_topics = models.ManyToManyField("questions.Topic", blank=True, related_name="+")

    class Meta:
        verbose_name = "Sinf mashq sozlamasi"
        verbose_name_plural = "Sinf mashq sozlamalari"

    def __str__(self):
        return f"{self.school_class} mashq sozlamasi"


class PracticeAttempt(models.Model):
    class Mode(models.TextChoices):
        SELECTED = "selected", "Tanlangan mavzular"
        WEAK = "weak", "Zaif mavzular"
        MISTAKES = "mistakes", "Xatolar ustida"

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="practice_attempts")
    subject = models.ForeignKey(
        "questions.Subject", on_delete=models.SET_NULL, null=True, blank=True, related_name="+"
    )
    topics = models.ManyToManyField("questions.Topic", blank=True, related_name="+")
    mode = models.CharField(max_length=10, choices=Mode.choices, default=Mode.SELECTED)
    question_count = models.PositiveSmallIntegerField("So'ralgan savollar soni", default=10)
    learning_mode = models.BooleanField("O'rganish rejimi", default=True)
    time_limit_seconds = models.PositiveIntegerField("Taymer (soniya, 0 — yo'q)", default=0)
    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    correct = models.PositiveSmallIntegerField(default=0)
    total = models.PositiveSmallIntegerField(default=0)
    percent = models.FloatField(default=0)

    class Meta:
        verbose_name = "Mashq urinishi"
        verbose_name_plural = "Mashq urinishlari"
        ordering = ["-started_at"]


class PracticeAnswer(models.Model):
    attempt = models.ForeignKey(PracticeAttempt, on_delete=models.CASCADE, related_name="answers")
    question = models.ForeignKey(
        "questions.Question", on_delete=models.SET_NULL, null=True, blank=True, related_name="+"
    )
    topic = models.ForeignKey(
        "questions.Topic", on_delete=models.SET_NULL, null=True, blank=True, related_name="+"
    )
    order = models.PositiveSmallIntegerField(default=0)
    # savolning urinish paytidagi nusxasi: {"text","code","input_values","image","topic","options":[{id,text,is_correct}]}
    snapshot = models.JSONField(default=dict)
    option_order = models.JSONField(default=list)
    selected_option_ids = models.JSONField(default=list, blank=True)
    is_correct = models.BooleanField(default=False)
    answered_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "Mashq javobi"
        verbose_name_plural = "Mashq javoblari"
        ordering = ["attempt", "order"]
        constraints = [
            models.UniqueConstraint(fields=["attempt", "order"], name="uniq_practice_answer_order")
        ]


class StudentTopicStat(models.Model):
    """Yig'ma jadval (tezlik uchun): o'quvchining mavzu (yoki PCEP bo'limi) bo'yicha javoblari."""

    class Source(models.TextChoices):
        ROOM = "room", "Guruh o'yini"
        PRACTICE = "practice", "Mashq"
        PCEP = "pcep", "PCEP"

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="topic_stats")
    source = models.CharField(max_length=10, choices=Source.choices)
    topic = models.ForeignKey(
        "questions.Topic", on_delete=models.CASCADE, null=True, blank=True, related_name="+"
    )
    pcep_section = models.CharField(max_length=10, blank=True)
    answered = models.PositiveIntegerField(default=0)
    correct = models.PositiveIntegerField(default=0)
    recent = models.JSONField("Oxirgi 10 ta javob natijasi", default=list)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "O'quvchi mavzu statistikasi"
        verbose_name_plural = "O'quvchi mavzu statistikalari"
        constraints = [
            models.UniqueConstraint(
                fields=["student", "source", "topic", "pcep_section"], name="uniq_student_topic_stat"
            ),
            # NULL topic (PCEP) qatorlari uchun: bo'lim bo'yicha ham unikal
            models.UniqueConstraint(
                fields=["student", "source", "pcep_section"],
                condition=Q(topic__isnull=True),
                name="uniq_student_pcep_stat",
            ),
        ]
