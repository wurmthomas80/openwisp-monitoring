from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("device_monitoring", "0009_update_device_status_for_disabled_critical_checks"),
    ]

    operations = [
        migrations.AddField(
            model_name="wifisession",
            name="ipv4_address",
            field=models.GenericIPAddressField(
                blank=True,
                null=True,
                protocol="IPv4",
                verbose_name="IPv4 address",
            ),
        ),
        migrations.AddField(
            model_name="wifisession",
            name="hostname",
            field=models.CharField(
                blank=True,
                max_length=253,
                null=True,
                verbose_name="hostname",
            ),
        ),
    ]
