from rest_framework import serializers

from course.models import Courses
from modules.serializers import ModuleSerializer


class CourseSerializer(serializers.ModelSerializer):

    modules=ModuleSerializer(many=True,read_only=True )

    class Meta:
        model = Courses

        fields = '__all__'

        read_only_fields = ['trainer', 'created_at']