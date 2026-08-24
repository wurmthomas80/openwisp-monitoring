from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("device_monitoring", "0010_wifisession_ip_hostname"),
    ]

    operations = [
        migrations.AddField(
            model_name="wifisession",
            name="channel",
            field=models.PositiveSmallIntegerField(
                blank=True,
                null=True,
                verbose_name="channel",
            ),
        ),
        migrations.AddField(
            model_name="wifisession",
            name="signal",
            field=models.SmallIntegerField(
                blank=True,
                null=True,
                verbose_name="signal",
            ),
        ),
        migrations.AddField(
            model_name="wifisession",
            name="signal_min",
            field=models.SmallIntegerField(
                blank=True,
                null=True,
                verbose_name="minimum signal",
            ),
        ),
        migrations.AddField(
            model_name="wifisession",
            name="signal_max",
            field=models.SmallIntegerField(
                blank=True,
                null=True,
                verbose_name="maximum signal",
            ),
        ),
    ]
