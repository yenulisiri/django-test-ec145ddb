from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_model_creation(self):
        """Test creating a Calculation model instance."""
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='add',
            result=15.0
        )
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)
        self.assertIsNotNone(calculation.timestamp)

    def test_calculation_model_string_representation(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            num1=7.5,
            num2=2.5,
            operation='divide',
            result=3.0
        )
        self.assertEqual(str(calculation), '7.5 divide 2.5 = 3.0')
    
    def test_calculation_model_validation(self):
        """Test model field validations."""
        calculation = Calculation(num1=1.0, num2=2.0, operation='add', result=3.0)
        try:
            calculation.full_clean()  # Trigger validation
        except ValidationError as e:
            self.fail("ValidationError raised unexpectedly: {}".format(e))