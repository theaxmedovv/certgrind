from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('quiz', '0003_poweruplog_freeze_seconds'),
    ]

    operations = [
        migrations.AddField(
            model_name='participant',
            name='wrong_streak',
            field=models.PositiveSmallIntegerField(default=0, verbose_name='Ketma-ket xatolar'),
        ),
    ]
