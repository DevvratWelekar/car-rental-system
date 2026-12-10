from django.test import TestCase
from django.contrib.auth.models import User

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


class SignInTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='rider',
            password='test-password-123',
        )

    def test_signin_page_renders_accessible_form_and_image(self):
        response = self.client.get('/signin')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<title>Sign in | RideNest</title>')
        self.assertContains(response, 'username and password you created')
        self.assertContains(response, 'for="loginusername"')
        self.assertContains(response, 'autocomplete="current-password"')
        self.assertContains(response, 'static/login.jpg')
        self.assertContains(response, 'Create an account')

    def test_valid_credentials_log_user_in_and_redirect_to_fleet(self):
        response = self.client.post('/signin', {
            'loginusername': self.user.username,
            'loginpassword': 'test-password-123',
        })

        self.assertRedirects(response, '/vehicles')
        self.assertEqual(
            self.client.session['_auth_user_id'],
            str(self.user.pk),
        )

    def test_invalid_or_missing_credentials_show_error_without_server_error(self):
        for credentials in (
            {'loginusername': 'rider', 'loginpassword': 'incorrect'},
            {},
        ):
            with self.subTest(credentials=credentials):
                response = self.client.post('/signin', credentials, follow=True)

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'Invalid credentials')
