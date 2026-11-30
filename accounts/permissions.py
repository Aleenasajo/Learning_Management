from rest_framework.permissions import BasePermission,SAFE_METHODS



class IsOwner(BasePermission):

    def has_object_permission(self, request, view, obj):
        
        return request.user == obj.user

class IsCourseOwner(BasePermission):

    def has_object_permission(self, request, view, obj):
        return request.user == obj.trainer.user
    

class IsTrainer(BasePermission):

    def has_permission(self, request, view):
         
        return (request.user.is_authenticated and request.user.role == 'trainer')
    

class IsStudent(BasePermission):

    def has_permission(self, request, view):
        return (request.user.is_authenticated and request.user.role == 'student')


class IsCourseOwnerOrStudent(BasePermission):

    def has_object_permission(self, request, view, obj):

        if request.user.role == 'student':

            return request.method in SAFE_METHODS

        if request.user.role == 'trainer':

            return  request.user == obj.trainer.user

        return False

from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsModuleOwnerOrStudent(BasePermission):

    def has_object_permission(self, request, view, obj):

        if request.user.role == 'student':
            
            return request.method in SAFE_METHODS

        if request.user.role == 'trainer':

            return request.user == obj.course.trainer.user

        return False
    
class IsLessonOwnerOrStudent(BasePermission):

    def has_object_permission(self, request, view, obj):

        if request.user.role == 'student':

            return request.method in SAFE_METHODS

        if request.user.role == 'trainer':
            
            return request.user == obj.module.course.trainer.user

        return False