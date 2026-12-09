"""Ma'lumot migratsiyasi: bo'sh fingerprint'li savollarga (admin orqali qo'shilganlar) fingerprint beradi.

Sxema o'zgarmaydi. Fingerprint allaqachon bor savollarga TEGMAYDI.
"""
import hashlib

from django.db import migrations

from pcep.fingerprint import question_fingerprint


def fill(apps, schema_editor):
    Q = apps.get_model("pcep", "PcepQuestion")
    used = set(Q.objects.exclude(fingerprint="").values_list("fingerprint", flat=True))
    for q in Q.objects.filter(fingerprint="").order_by("id"):
        fp = question_fingerprint(q.bank, q.text, q.code, q.question_type, q.interaction)
        if fp in used:  # bank+matn+kod bir xil boshqa savol bor: unikalikni saqlash uchun id bilan farqlanadi
            fp = hashlib.sha256(f"{fp}|{q.pk}".encode()).hexdigest()
        used.add(fp)
        q.fingerprint = fp
        q.save(update_fields=["fingerprint"])


class Migration(migrations.Migration):
    dependencies = [("pcep", "0003_pcepattempt_student")]
    operations = [migrations.RunPython(fill, migrations.RunPython.noop)]
