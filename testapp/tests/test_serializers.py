from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_serializer_valid_data(self):
        """Test serializer with valid data."""
        valid_data = {
            'num1': 5.0,
            'num2': 2.5,
            'operation': 'multiply'
        }
        serializer = CalculationSerializer(data=valid_data)
        self.assertTrue(serializer.is_valid())
        
        serializer.save()
        self.assertTrue(Calculation.objects.filter(num1=5.0, num2=2.5, operation='multiply').exists())
        calc = Calculation.objects.get(num1=5.0, num2=2.5, operation='multiply')
        self.assertEqual(calc.result, 12.5)


    def test_calculation_serializer_invalid_data_missing_field(self):
        """Test serializer with invalid data (missing field)."""
        invalid_data = {
            'num1': 5.0,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_calculation_serializer_invalid_data_invalid_operation(self):
        """Test serializer with invalid data (invalid operation)."""
        invalid_data = {
            'num1': 5.0,
            'num2': 2.5,
            'operation': 'invalid'
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_calculation_serializer_divide_by_zero(self):
        """Test serializer handles divide by zero."""
        data = {'num1': 10, 'num2': 0, 'operation': 'divide'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], "Cannot divide by zero.")