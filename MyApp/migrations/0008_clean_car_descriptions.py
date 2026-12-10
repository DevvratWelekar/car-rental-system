from django.db import migrations


CAR_DESCRIPTIONS = {
    "Renault": "Comfortable air-conditioned cabin, seating for 5, and Apple CarPlay.",
    "Alto 800": "Comfortable air-conditioned cabin, seating for 5, and voice recognition.",
    "Innova Crysta": (
        "Comfortable air-conditioned cabin, seating for 7 or 8 depending on the "
        "variant, and Bluetooth connectivity."
    ),
    "Chevy Traverse": (
        "Comfortable air-conditioned cabin, seating for 8, and automatic headlamps."
    ),
    "BMW X5": (
        "Comfortable air-conditioned cabin, seating for 5, and blind-spot detection."
    ),
    "Honda City": (
        "Comfortable air-conditioned cabin, seating for 5, and a high-speed alert."
    ),
    "Mercedes Benz": (
        "Comfortable air-conditioned cabin, seating for 5, and climate control."
    ),
    "Swift Dzire": "Comfortable air-conditioned cabin, seating for 5, and alloy wheels.",
    "KIA": "Comfortable air-conditioned cabin, seating for 5, and a passenger airbag.",
}


def clean_car_descriptions(apps, schema_editor):
    Car = apps.get_model("MyApp", "Car")
    cars = Car.objects.using(schema_editor.connection.alias)
    for car_name, description in CAR_DESCRIPTIONS.items():
        cars.filter(car_name=car_name).update(car_desc=description)


class Migration(migrations.Migration):

    dependencies = [
        ("MyApp", "0007_curated_fleet"),
    ]

    operations = [
        migrations.RunPython(clean_car_descriptions, migrations.RunPython.noop),
    ]
