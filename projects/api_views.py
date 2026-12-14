
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser

from .models import Project
from .serializers import ProjectSerializer


class ProjectListAPIView(APIView):

    permission_classes = [IsAdminUser]

    def get(self, request):

        projects = Project.objects.all().order_by('-id')

        serializer = ProjectSerializer(projects, many=True)

        return Response(serializer.data)
