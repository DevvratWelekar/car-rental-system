from django.db import migrations


CURATED_CARS = (
    (
        "Hyundai Creta",
        "Mid-size SUV with a comfortable cabin and practical ground clearance for city and highway drives.",
        2500,
        "catalog/images/cars/creta.png",
    ),
    (
        "Mahindra Thar",
        "Rugged 4x4 SUV for weekend escapes and rougher routes; confirm route suitability before booking.",
        3000,
        "catalog/images/cars/thar.jpg",
    ),
    (
        "Tata Nexon",
        "Compact SUV with a city-friendly footprint and higher ground clearance for everyday Indian roads.",
        2300,
        "catalog/images/cars/tata-nexon.jpg",
    ),
    (
        "Maruti Suzuki Brezza",
        "Practical compact SUV with a roomy cabin for city errands and highway trips.",
        2200,
        "catalog/images/cars/brezza.jpg",
    ),
    (
        "Audi Q5 Sportback",
        "Premium SUV with a refined cabin and relaxed highway comfort.",
        18000,
        "catalog/images/cars/audi-q5.jpg",
    ),
    (
        "Mercedes-Benz GLC",
        "Luxury SUV with an upscale cabin and comfort-focused long-distance driving.",
        20000,
        "catalog/images/cars/mercedes-glc.jpg",
    ),
)


def seed_curated_fleet(apps, schema_editor):
    Car = apps.get_model("MyApp", "Car")
    database = schema_editor.connection.alias
    cars = Car.objects.using(database)

    cars.filter(car_name="Swift Dezire").update(car_name="Swift Dzire")
    last_car_id = max(
        cars.order_by("-car_id").values_list("car_id", flat=True).first() or 0,
        0,
    )

    for name, description, price, image in CURATED_CARS:
        if cars.filter(car_name=name).exists():
            continue
        last_car_id += 1
        cars.create(
            car_id=last_car_id,
            car_name=name,
            car_desc=description,
            price=price,
            image=image,
        )


class Migration(migrations.Migration):

    dependencies = [
        ("MyApp", "0006_contact"),
    ]

    operations = [
        migrations.RunPython(seed_curated_fleet, migrations.RunPython.noop),
    ]
