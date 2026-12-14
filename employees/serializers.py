
from rest_framework import serializers
from .models import EmployeeProfile


class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeProfile

        fields = [
            'id',
            'employee_id',
            'phone',
            'department',
            'designation',
            'joining_date',
        ]

        read_only_fields = ['id', 'joining_date']
