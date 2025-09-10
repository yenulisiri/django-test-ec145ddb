from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user) # Authenticate the client

    def test_calculation_list_get(self):
        """Test GET request to retrieve a list of calculations."""
        Calculation.objects.create(num1=10.0, num2=5.0, operation='add', result=15.0)
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['num1'], 10.0)

    def test_calculation_create_post_add_float_001(self):
        """TC_ADD_FLOAT_001: Positive: Add two positive floating-point numbers"""
        url = reverse('calculation-list')
        data = {'num1': 3.14, 'num2': 2.71, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.85)

    def test_calculation_create_post_add_float_002(self):
        """TC_ADD_FLOAT_002: Positive: Add a positive and a negative floating-point number"""
        url = reverse('calculation-list')
        data = {'num1': 10.5, 'num2': -5.25, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.25)

    def test_calculation_create_post_add_float_003(self):
        """TC_ADD_FLOAT_003: Negative: Invalid input data type (string)"""
        url = reverse('calculation-list')
        data = {'num1': 'invalid', 'num2': 2.71, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculation_create_post_add_float_004(self):
        """TC_ADD_FLOAT_004: Negative: Missing input parameter"""
        url = reverse('calculation-list')
        data = {'num1': 3.14, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculation_create_post_sub_fp_001(self):
        """SUB_FP_001: Positive: Subtracting two positive floating-point numbers"""
        url = reverse('calculation-list')
        data = {'num1': 10.5, 'num2': 5.2, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.3)

    def test_calculation_create_post_sub_fp_002(self):
        """SUB_FP_002: Positive: Subtracting a negative floating-point number from a positive floating-point number"""
        url = reverse('calculation-list')
        data = {'num1': 7.8, 'num2': -2.1, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 9.9)

    def test_calculation_create_post_sub_fp_003(self):
        """SUB_FP_003: Negative: Invalid Input - Number1 is not a number"""
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 5.2, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculation_create_post_sub_fp_004(self):
        """SUB_FP_004: Negative: Number2 is null"""
        url = reverse('calculation-list')
        data = {'num1': 10.5, 'operation': 'subtract'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculation_create_post_mul_fp_001(self):
        """TC_MUL_FP_001: Positive: Multiply two positive floating-point numbers"""
        url = reverse('calculation-list')
        data = {'num1': 2.5, 'num2': 3.2, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 8.0)

    def test_calculation_create_post_mul_fp_002(self):
        """TC_MUL_FP_002: Positive: Multiply a positive and a negative floating-point number"""
        url = reverse('calculation-list')
        data = {'num1': 4.8, 'num2': -1.5, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -7.2)

    def test_calculation_create_post_mul_fp_003(self):
        """TC_MUL_FP_003: Negative: Multiply with invalid input type (String)"""
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 5.0, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculation_create_post_mul_fp_004(self):
        """TC_MUL_FP_004: Negative: Multiply with missing input"""
        url = reverse('calculation-list')
        data = {'num1': 7.5, 'operation': 'multiply'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculation_create_post_div_fp_001(self):
        """DIV_FP_001: Positive: Divide two positive floating-point numbers"""
        url = reverse('calculation-list')
        data = {'num1': 10.5, 'num2': 2.5, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 4.2)

    def test_calculation_create_post_div_fp_002(self):
        """DIV_FP_002: Positive: Divide a negative floating-point number by a positive floating-point number"""
        url = reverse('calculation-list')
        data = {'num1': -15.75, 'num2': 3.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -5.25)

    def test_calculation_create_post_div_fp_003(self):
        """DIV_FP_003: Negative: Attempt to divide by zero"""
        url = reverse('calculation-list')
        data = {'num1': 7.8, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)
        self.assertEqual(response.data['non_field_errors'][0], "Cannot divide by zero.")

    def test_calculation_create_post_div_fp_004(self):
        """DIV_FP_004: Negative: Input validation - Non-numeric dividend"""
        url = reverse('calculation-list')
        data = {'num1': 'abc', 'num2': 5.0, 'operation': 'divide'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
    
    def test_calculation_detail_get(self):
        """Test GET request to retrieve a specific calculation."""
        calculation = Calculation.objects.create(num1=5.0, num2=2.0, operation='add', result=7.0)
        url = reverse('calculation-detail', args=[calculation.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 7.0)

    def test_calculation_detail_delete(self):
        """Test DELETE request to delete a specific calculation."""
        calculation = Calculation.objects.create(num1=5.0, num2=2.0, operation='add', result=7.0)
        url = reverse('calculation-detail', args=[calculation.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Calculation.objects.filter(id=calculation.id).exists())

    def test_calculation_detail_get_not_found(self):
        """Test GET request for a non-existent calculation."""
        url = reverse('calculation-detail', args=[999])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_delete_not_found(self):
        """Test DELETE request for a non-existent calculation."""
        url = reverse('calculation-detail', args=[999])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)