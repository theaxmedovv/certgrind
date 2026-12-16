from django.db import migrations, models


def fill_usernames(apps, schema_editor):
    """Mavjud o'quvchilarga login: ismidan (ali, ali2, ...). Keyin o'quvchi yoki o'qituvchi o'zgartira oladi."""
    from students import logins

    Student = apps.get_model("students", "Student")
    taken = set()
    for s in Student.objects.order_by("id"):
        s.username = logins.suggest(s.first_name, taken.__contains__)
        taken.add(s.username)
        s.save(update_fields=["username"])


class Migration(migrations.Migration):

    dependencies = [
        ("students", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="student",
            name="username",
            field=models.CharField(max_length=30, null=True, verbose_name="Login"),
        ),
        migrations.RunPython(fill_usernames, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="student",
            name="username",
            field=models.CharField(max_length=30, unique=True, verbose_name="Login"),
        ),
        migrations.AlterField(
            model_name="student",
            name="code_hash",
            field=models.CharField(editable=False, max_length=64),
        ),
    ]
