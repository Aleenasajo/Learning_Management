from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.generics import RetrieveUpdateDestroyAPIView
from rest_framework.response import Response

from rest_framework import authentication,permissions
from django.shortcuts import get_object_or_404

from modules.models import Module
from modules.serializers import ModuleSerializer
from course.models import Courses
from accounts.permissions import IsModuleOwnerOrStudent


class ModuleCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk=None):

        course_object = get_object_or_404(Courses, id=pk)

        if request.user.role == 'trainer':

            if course_object.trainer.user != request.user:
                return Response({"message": "You can only view your own course modules"})

        elif request.user.role != 'student':

            return Response({"message": "Permission denied"})

        module_objects = Module.objects.filter(course=course_object)

        serializer = ModuleSerializer(module_objects, many=True)

        return Response(serializer.data)

    def post(self, request, pk=None):

        if request.user.role != 'trainer':

            return Response({"message": "Only trainers can create modules"})

        course_object = get_object_or_404(Courses, id=pk)

        if course_object.trainer.user != request.user:

            return Response({"message": "You cannot add modules to this course"})

        serializer = ModuleSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(course=course_object)

            return Response(serializer.data)

        return Response(serializer.errors)


class ModuleRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated, IsModuleOwnerOrStudent]

    serializer_class = ModuleSerializer
    queryset = Module.objects.all()
