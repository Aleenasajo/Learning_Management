from rest_framework import serializers
from modules.models import Module
from lessons.serializers import LessonSerializer


class ModuleSerializer(serializers.ModelSerializer):

    lessons=LessonSerializer(many=True,read_only=True)
    
    class Meta:

        model = Module

        fields = '__all__'

        read_only_fields = ['created_at', 'course']