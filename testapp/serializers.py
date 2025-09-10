from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation
from rest_framework.exceptions import ValidationError

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operation', 'result', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate(self, data):
        num1 = data.get('num1')
        num2 = data.get('num2')
        operation = data.get('operation')

        if not all([num1 is not None, num2 is not None, operation]):
            raise ValidationError("Must provide num1, num2, and operation.")

        if operation not in ['add', 'subtract', 'multiply', 'divide']:
            raise ValidationError("Operation must be one of: add, subtract, multiply, divide")

        return data

    def create(self, validated_data):
        num1 = validated_data['num1']
        num2 = validated_data['num2']
        operation = validated_data['operation']
        result = None

        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 == 0:
                raise ValidationError("Cannot divide by zero.")
            result = num1 / num2

        validated_data['result'] = result
        return super().create(validated_data)