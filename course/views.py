from django.shortcuts import render

# Create your views here.
from rest_framework.generics import  ListCreateAPIView,RetrieveUpdateDestroyAPIView

from rest_framework import authentication,permissions

from course.models import Courses
from course.serializers import CourseSerializer

from accounts.permissions import IsStudent,IsTrainer,IsCourseOwnerOrStudent



class CourseListCreateView(ListCreateAPIView):

    queryset = Courses.objects.all()
    serializer_class = CourseSerializer
    authentication_classes = [authentication.TokenAuthentication]

    def get_permissions(self):

        if self.request.method == 'GET':
            return [permissions.IsAuthenticated(), IsStudent()]

        return [permissions.IsAuthenticated(), IsTrainer()]

    def perform_create(self, serializer):
        serializer.save(trainer=self.request.user.trainer_profile)


class CourseRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):
   
    queryset = Courses.objects.all()
    serializer_class = CourseSerializer
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated,IsCourseOwnerOrStudent]