import secrets

from django.db import migrations, models

import questions.models

ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def fill_codes(apps, schema_editor):
    SchoolClass = apps.get_model("questions", "SchoolClass")
    used = set()
    for c in SchoolClass.objects.all():
        while True:
            code = "".join(secrets.choice(ALPHABET) for _ in range(6))
            if code not in used:
                break
        used.add(code)
        c.code = code
        c.save(update_fields=["code"])


class Migration(migrations.Migration):

    dependencies = [
        ("questions", "0005_set_allocation_random"),
    ]

    operations = [
        migrations.AddField(
            model_name="schoolclass",
            name="requires_approval",
            field=models.BooleanField(
                default=False,
                help_text="Yoqilsa, yangi o'quvchi o'qituvchi tasdiqlagandan keyingina kira oladi",
                verbose_name="Ro'yxatdan o'tishni tasdiqlash",
            ),
        ),
        migrations.AddField(
            model_name="schoolclass",
            name="code",
            field=models.CharField(max_length=8, null=True, verbose_name="Sinf kodi"),
        ),
        migrations.RunPython(fill_codes, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="schoolclass",
            name="code",
            field=models.CharField(
                default=questions.models.generate_class_code,
                editable=False,
                max_length=8,
                unique=True,
                verbose_name="Sinf kodi",
            ),
        ),
    ]
