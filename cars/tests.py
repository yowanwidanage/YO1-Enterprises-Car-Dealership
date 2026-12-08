
from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Car, TestDrive


class CarModelTests(TestCase):

    def setUp(self):
        self.car = Car.objects.create(
            make='Toyota',
            model='Corolla',
            category='Sedan',
            year=2022,
            price=8500000,
            description='Test car for the dealership.',
            image='cars/test.jpg',
            is_sold=False
        )

    def test_car_creation(self):
        self.assertEqual(self.car.make, 'Toyota')
        self.assertEqual(self.car.model, 'Corolla')
        self.assertFalse(self.car.is_sold)

    def test_car_string_representation(self):
        self.assertEqual(
            str(self.car),
            'Toyota Corolla (2022)'
        )


class CarViewTests(TestCase):

    def setUp(self):
        self.available_car = Car.objects.create(
            make='Toyota',
            model='Corolla',
            category='Sedan',
            year=2022,
            price=8500000,
            description='Available Toyota car.',
            image='cars/toyota.jpg',
            is_sold=False
        )

        self.sold_car = Car.objects.create(
            make='Honda',
            model='Civic',
            category='Sedan',
            year=2021,
            price=7500000,
            description='Sold Honda car.',
            image='cars/honda.jpg',
            is_sold=True
        )

    def test_homepage_loads(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)

    def test_car_list_loads(self):
        response = self.client.get(reverse('car_list'))

        self.assertEqual(response.status_code, 200)

    def test_sold_cars_not_displayed(self):
        response = self.client.get(reverse('car_list'))

        self.assertContains(response, 'Corolla')
        self.assertNotContains(response, 'Civic')

    def test_car_details_load(self):
        response = self.client.get(
            reverse('car_detail', args=[self.available_car.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Toyota')
        self.assertContains(response, 'Corolla')

    def test_filter_by_make(self):
        response = self.client.get(
            reverse('car_list'),
            {'make': 'Toyota'}
        )

        self.assertContains(response, 'Corolla')
        self.assertNotContains(response, 'Civic')

    def test_sort_by_lowest_price(self):
        response = self.client.get(
            reverse('car_list'),
            {'sort': 'low'}
        )

        self.assertEqual(response.status_code, 200)

        cars = list(response.context['cars'])

        self.assertEqual(
            cars[0].make,
            'Toyota'
        )


class TestDriveTests(TestCase):

    def setUp(self):
        self.car = Car.objects.create(
            make='Toyota',
            model='Camry',
            category='Sedan',
            year=2023,
            price=12000000,
            description='Test drive vehicle.',
            image='cars/camry.jpg',
            is_sold=False
        )

    def test_test_drive_booking(self):
        booking_date = (
            timezone.localdate() + timedelta(days=7)
        )

        response = self.client.post(
            reverse(
                'book_test_drive',
                args=[self.car.pk]
            ),
            {
                'customer_name': 'Test Customer',
                'email': 'customer@example.com',
                'phone': '0771234567',
                'booking_date': booking_date.isoformat(),
                'message': 'I would like to test drive this car.'
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            TestDrive.objects.count(),
            1
        )

        booking = TestDrive.objects.first()

        self.assertEqual(
            booking.car,
            self.car
        )

    def test_sold_car_cannot_be_booked(self):
        self.car.is_sold = True
        self.car.save()

        response = self.client.get(
            reverse(
                'book_test_drive',
                args=[self.car.pk]
            )
        )

        self.assertEqual(response.status_code, 404)
