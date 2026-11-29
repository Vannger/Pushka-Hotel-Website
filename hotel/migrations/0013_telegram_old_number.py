"""Telegram stays on the old number: the new one has no Telegram account."""

from django.db import migrations

TELEGRAM = "+7 965 317-40-32"


def forwards(apps, schema_editor):
    HotelInfo = apps.get_model("hotel", "HotelInfo")
    HotelInfo.objects.filter(pk=1).update(telegram=TELEGRAM)


class Migration(migrations.Migration):
    dependencies = [("hotel", "0012_new_phone_five_featured")]
    operations = [migrations.RunPython(forwards, migrations.RunPython.noop)]
