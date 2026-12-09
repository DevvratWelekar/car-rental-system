from django.test import TestCase

from .models import Car, Order


class HomePageTests(TestCase):
    def test_homepage_shows_brand_and_curated_featured_cars(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'RideNest')
        self.assertContains(response, 'Hyundai Creta')
        self.assertContains(response, '₹2500')

    def test_homepage_shows_fleet_fallback_when_no_cars_exist(self):
        Car.objects.all().delete()

        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'City drives')
        self.assertContains(response, 'Weekend escapes')


class BookingReceiptTests(TestCase):
    def test_booking_page_contains_branded_receipt_fields(self):
        response = self.client.get('/bill')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'RideNest Car Rentals')
        self.assertContains(response, 'Rental Manager')
        self.assertContains(response, 'receipt-customer-name')
        self.assertContains(response, 'receipt-daily-rate')

    def test_photo_credits_are_available_from_the_site(self):
        response = self.client.get('/image-credits')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'CC BY-SA 4.0')
        self.assertContains(response, 'DjDavid1998')


class FleetPopularityTests(TestCase):
    def test_fleet_marks_all_cars_tied_for_most_booking_requests(self):
        Car.objects.create(car_name='Alto 800')
        Car.objects.create(car_name='Innova Crysta')
        Order.objects.create(cars='Alto 800')
        Order.objects.create(cars='Alto 800')
        Order.objects.create(cars='Innova Crysta')
        Order.objects.create(cars='Innova Crysta')
        Order.objects.create(cars='Hyundai Creta')

        response = self.client.get('/vehicles')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Most requested', count=2)
