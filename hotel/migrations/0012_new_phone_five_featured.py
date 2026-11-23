"""Switch to the new phone number and show one bed photo of every room first.

The call buttons and WhatsApp use the phone number (Telegram: see 0013). MAX has
its own link and is left as it is. Suites 5 and 6 already have a photo shown
first (migration 0011); suites 2, 3 and 4 get their first photo, a view of
the bed. A fresh site gets the same from photos/photos.json.
"""

from django.db import migrations

PHONE = "+7 965 332-40-27"
FIRST_PHOTO = {2: "suite-2-01", 3: "suite-3-01", 4: "suite-4-01"}


def forwards(apps, schema_editor):
    HotelInfo = apps.get_model("hotel", "HotelInfo")
    info, _created = HotelInfo.objects.get_or_create(pk=1)
    info.phone = info.whatsapp = info.telegram = PHONE
    info.save(update_fields=["phone", "whatsapp", "telegram"])

    SuitePhoto = apps.get_model("hotel", "SuitePhoto")
    for number, stem in FIRST_PHOTO.items():
        photos = SuitePhoto.objects.filter(suite__number=number)
        if not photos.filter(image__startswith="suites/" + stem).update(featured=True):
            first = photos.order_by("order", "pk").first()
            if first:
                SuitePhoto.objects.filter(pk=first.pk).update(featured=True)


class Migration(migrations.Migration):
    dependencies = [("hotel", "0011_two_featured_photos")]
    operations = [migrations.RunPython(forwards, migrations.RunPython.noop)]
