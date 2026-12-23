from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.urls import reverse
from django.utils.html import format_html

from .fingerprint import OFFICIAL_MODULES, question_fingerprint


class PcepModule(models.Model):
    # PCEP imtihonining rasmiy modullari. 5 va undan kattasi — o'qituvchi qo'shgan qo'shimcha modul (pcep/modules.py):
    # o'z modul testi bor, lekin aralash test va imtihonga kirmaydi.
    OFFICIAL = OFFICIAL_MODULES     # (1, 2, 3, 4)

    number = models.PositiveSmallIntegerField("Modul raqami", unique=True)
    title = models.CharField("Nomi", max_length=200)
    exam_weight = models.PositiveSmallIntegerField("Imtihondagi ulushi (%)")

    class Meta:
        ordering = ["number"]
        verbose_name = "PCEP moduli"
        verbose_name_plural = "PCEP modullari"

    def __str__(self):
        return f"{self.number}-modul · {self.title}"

    @property
    def is_extra(self):
        return self.number not in self.OFFICIAL


class PcepQuestion(models.Model):
    BANK_MODULE, BANK_PRACTICE, BANK_FINAL = "module", "practice", "final"
    BANKS = [(BANK_MODULE, "Modul testi"), (BANK_PRACTICE, "Practice Test"), (BANK_FINAL, "Final Practice Test")]
    SINGLE, MULTIPLE = "single", "multiple"
    MATCH, ORDER, CATEGORIZE, CODE_GAP = "match", "order", "categorize", "code_gap"
    TYPES = [(SINGLE, "Bitta javob"), (MULTIPLE, "Bir nechta javob"), (MATCH, "Moslashtirish"),
             (ORDER, "Tartiblash"), (CATEGORIZE, "Guruhlash"), (CODE_GAP, "Kodga joylash")]
    INTERACTIVE = (MATCH, ORDER, CATEGORIZE, CODE_GAP)

    bank = models.CharField("Bo'lim", max_length=10, choices=BANKS, default=BANK_MODULE, db_index=True)
    module = models.ForeignKey(PcepModule, null=True, blank=True, on_delete=models.SET_NULL, related_name="questions")
    section = models.CharField("PCEP bo'limi", max_length=10, blank=True)
    text = models.TextField("Savol matni")
    code = models.TextField("Kod", blank=True)
    image = models.ImageField("Rasm", upload_to="pcep/", blank=True)
    question_type = models.CharField(max_length=12, choices=TYPES, default=SINGLE)
    interaction = models.JSONField("Interaktiv ma'lumot", default=dict, blank=True)
    source_file = models.CharField("Manba fayli", max_length=300, blank=True)
    source_ref = models.CharField("Manbadagi raqam", max_length=40, blank=True)
    converted_from = models.CharField("Asl tur", max_length=30, blank=True, help_text="Masalan: drag_drop, fill_gaps")
    explanation_uz = models.JSONField("Tushuntirish (UZ)", default=dict, blank=True)
    explanation_en = models.TextField("Asl izoh (EN)", blank=True)
    fingerprint = models.CharField(max_length=64, unique=True, editable=False)
    verified = models.BooleanField("Matn tekshirilgan", default=False)
    needs_review = models.BooleanField("Tekshirish kerak", default=False)
    review_note = models.CharField(max_length=300, blank=True)

    class Meta:
        ordering = ["bank", "module__number", "source_ref"]
        verbose_name = "PCEP savoli"
        verbose_name_plural = "PCEP savollari"

    def __str__(self):
        return f"[{self.bank} {self.source_ref}] {self.text[:60]}"

    def compute_fingerprint(self):
        """Import bilan bir xil formula: sha256(to'plam | matn | kod) (interaktivda kod o'rniga interaction JSON)."""
        module = self.module.number if self.module_id else None
        return question_fingerprint(self.bank, self.text, self.code, self.question_type, self.interaction, module)

    def clean(self):
        """Admin/forma uchun: takror bo'lsa tushunarli xato, aks holda fingerprint yangilanadi."""
        super().clean()
        fp = self.compute_fingerprint()
        dup = PcepQuestion.objects.filter(fingerprint=fp).exclude(pk=self.pk).first()
        if dup:
            url = reverse("admin:pcep_pcepquestion_change", args=[dup.pk])
            raise ValidationError(format_html(
                'Bunday savol allaqachon bor (bank, matn va kod bir xil): <a href="{}">savol #{}</a> ({} {}). '
                "Takror qo'shib bo'lmaydi: mavjudini tahrirlang yoki matn/kodni o'zgartiring.",
                url, dup.pk, dup.bank, dup.source_ref or "—"))
        self.fingerprint = fp

    def save(self, *args, **kwargs):
        if not self.fingerprint:
            self.fingerprint = self.compute_fingerprint()
            update_fields = kwargs.get("update_fields")
            if update_fields is not None:
                kwargs["update_fields"] = {*update_fields, "fingerprint"}
        super().save(*args, **kwargs)


class PcepOption(models.Model):
    question = models.ForeignKey(PcepQuestion, on_delete=models.CASCADE, related_name="options")
    text = models.TextField()
    is_correct = models.BooleanField(default=False)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.text[:60]


class PcepAttempt(models.Model):
    MODES = [("module", "Modul testi"), ("mixed", "Aralash test"), ("exam", "Imtihon rejimi"),
             ("mistakes", "Xatolar ustida"), ("practice", "Practice Test"), ("final", "Final Practice Test")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.CASCADE, related_name="pcep_attempts")
    student = models.ForeignKey("students.Student", null=True, blank=True, on_delete=models.CASCADE, related_name="pcep_attempts")
    mode = models.CharField(max_length=10, choices=MODES)
    module = models.ForeignKey(PcepModule, null=True, blank=True, on_delete=models.SET_NULL)
    total = models.PositiveSmallIntegerField(default=0)
    correct = models.PositiveSmallIntegerField(default=0)
    percent = models.FloatField(default=0)
    duration_seconds = models.PositiveIntegerField(default=0)
    timed = models.BooleanField(default=False)
    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-started_at"]


class PcepAttemptAnswer(models.Model):
    attempt = models.ForeignKey(PcepAttempt, on_delete=models.CASCADE, related_name="answers")
    question = models.ForeignKey(PcepQuestion, on_delete=models.CASCADE)
    order = models.PositiveSmallIntegerField(default=0)
    option_order = models.JSONField(default=list, blank=True)
    selected_option_ids = models.JSONField(default=list, blank=True)
    response = models.JSONField(default=dict, blank=True)  # interaktiv savollar uchun javob
    is_correct = models.BooleanField(default=False)
    flagged = models.BooleanField(default=False)

    class Meta:
        ordering = ["order"]


class PcepLessonOpen(models.Model):
    """O'quvchilarga ochilgan PCEP darsligi. Darslik matni fayllarda (pcep/darsliklar), shu sabab slug bilan saqlanadi:
    qator bor — darslik ochiq, yo'q — yopiq (o'quvchi uni ko'rmaydi). Qaysilarini ochishni o'qituvchi tanlaydi."""

    lesson = models.SlugField("Darslik", max_length=80, unique=True)
    opened_at = models.DateTimeField("Ochilgan vaqti", auto_now_add=True)
    opened_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL,
                                  related_name="+", verbose_name="Kim ochgan")

    class Meta:
        verbose_name = "Ochiq PCEP darsligi"
        verbose_name_plural = "Ochiq PCEP darsliklari"

    def __str__(self):
        return self.lesson
