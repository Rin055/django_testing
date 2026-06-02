from django.test import TestCase
from django.contrib.auth import get_user_model
from decimal import Decimal
from .models import Product, Review

User = get_user_model()


class UserRegistrationTests(TestCase):

    def test_user_registration_success(self):
        user = User.objects.create_user(
            username="mariam",
            email="mariam@gmail.com",
            password="StrongPass123"
        )

        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(user.username, "mariam")
        self.assertEqual(user.email, "mariam@gmail.com")

    def test_duplicate_email_registration(self):
        User.objects.create_user(
            username="user1",
            email="test@gmail.com",
            password="password123"
        )

        User.objects.create_user(
            username="user2",
            email="test@gmail.com",
            password="password123"
        )
        self.assertEqual(User.objects.filter(email="test@gmail.com").count(), 2)

    def test_registration_without_password(self):
        user = User.objects.create_user(
            username="user",
            email="user@gmail.com",
            password=None
        )

        self.assertFalse(user.has_usable_password())

    def test_registration_without_email(self):
        user = User.objects.create_user(
            username="user",
            email="",
            password="password123"
        )
        self.assertEqual(user.email, "")

    def test_registration_without_username(self):
        with self.assertRaises(Exception):
            User.objects.create_user(
                username="",
                email="user@gmail.com",
                password="password123"
            )



class ProductModelTests(TestCase):

    def setUp(self):
        self.product = Product.objects.create(
            name="Laptop",
            price=2500,
            currency="GEL"
        )

    def test_product_creation(self):
        self.assertEqual(Product.objects.count(), 1)

    def test_product_name_saved_correctly(self):
        self.assertEqual(self.product.name, "Laptop")

    def test_product_price_saved_correctly(self):
        self.assertEqual(self.product.price, Decimal("2500.00"))

    def test_product_currency_saved_correctly(self):
        self.assertEqual(self.product.currency, "GEL")

    def test_product_str_method(self):
        self.assertEqual(str(self.product), "Laptop")

    def test_invalid_product_creation(self):
        with self.assertRaises(Exception):
            Product.objects.create(
                name="",
                price=-100,
                currency=""
            )


class ReviewModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="mariam",
            email="mariam@gmail.com",
            password="password123"
        )

        self.product = Product.objects.create(
            name="Phone",
            price=1500,
            currency="GEL"
        )

    def test_review_creation(self):
        review = Review.objects.create(
            product=self.product,
            user=self.user,
            rating=5,
            comment="Excellent"
        )

        self.assertEqual(Review.objects.count(), 1)
        self.assertEqual(review.rating, 5)

    def test_rating_cannot_be_greater_than_five(self):
        with self.assertRaises(Exception):
            Review.objects.create(
                product=self.product,
                user=self.user,
                rating=6,
                comment="Invalid rating"
            )

    def test_review_can_be_created_without_user(self):
        review = Review.objects.create(
            product=self.product,
            user=None,
            rating=4,
            comment="Anonymous review"
        )

        self.assertIsNone(review.user)

    def test_review_deleted_when_product_deleted(self):
        Review.objects.create(
            product=self.product,
            user=self.user,
            rating=5
        )

        self.product.delete()

        self.assertEqual(Review.objects.count(), 0)

    def test_review_remains_when_user_deleted(self):
        review = Review.objects.create(
            product=self.product,
            user=self.user,
            rating=4
        )

        self.user.delete()

        review.refresh_from_db()

        self.assertIsNone(review.user)