from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.generics import RetrieveUpdateDestroyAPIView
from rest_framework.response import Response
from rest_framework import authentication,permissions
from django.shortcuts import get_object_or_404

from lessons.models import Lesson
from lessons.serializers import LessonSerializer
from modules.models import Module
from accounts.permissions import IsLessonOwnerOrStudent


class LessonCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk=None):

        module_object = get_object_or_404(Module, id=pk)

        if request.user.role == 'trainer':

            if module_object.course.trainer.user != request.user:

                return Response({"message": "Permission denied"})

        elif request.user.role != 'student':

            return Response({"message": "Permission denied"})

        lesson_objects = Lesson.objects.filter(module=module_object)

        serializer = LessonSerializer(lesson_objects, many=True)

        return Response(serializer.data)

    def post(self, request, pk=None):

        if request.user.role != 'trainer':

            return Response({"message": "Only trainers can create lessons"})

        module_object = get_object_or_404(Module, id=pk)

        if module_object.course.trainer.user != request.user:

            return Response({"message": "You cannot add lessons to this module"})

        serializer = LessonSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(module=module_object)

            return Response(serializer.data)

        return Response(serializer.errors)


class LessonRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated, IsLessonOwnerOrStudent]

    serializer_class = LessonSerializer

    queryset = Lesson.objects.all()