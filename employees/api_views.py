
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser

from .models import EmployeeProfile
from .serializers import EmployeeSerializer


class EmployeeListAPIView(APIView):

    permission_classes = [IsAdminUser]

    def get(self, request):

        employees = EmployeeProfile.objects.select_related(
            'user'
        ).all().order_by('id')

        serializer = EmployeeSerializer(employees, many=True)

        return Response(serializer.data)
