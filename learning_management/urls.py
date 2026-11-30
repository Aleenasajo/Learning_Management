"""
URL configuration for learning_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from accounts.views import SignUpView
from accounts.views import TrainerRetriveUpdateDeleteView
from accounts.views import StudentRetriveUpdateDeleteView
from accounts.views import AuthUserDetailView

from rest_framework.authtoken.views import ObtainAuthToken

from course.views import CourseListCreateView
from course.views import CourseRetrieveUpdateDeleteView

from modules.views import ModuleCreateView
from modules.views import ModuleRetrieveUpdateDeleteView

from lessons.views import LessonCreateView
from lessons.views import LessonRetrieveUpdateDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    #======account=======

    path('accounts/register/',SignUpView.as_view()),
    path('accounts/token/',ObtainAuthToken.as_view()),
    path('accounts/me/',AuthUserDetailView.as_view()),

    #=============student,trainer=======================
    path('trainer/<int:pk>/',TrainerRetriveUpdateDeleteView.as_view()),
    path('student/<int:pk>/',StudentRetriveUpdateDeleteView.as_view()),

    #============course====================================
    path('course/',CourseListCreateView.as_view()),
    path('course/<int:pk>/',CourseRetrieveUpdateDeleteView.as_view()),

    #=====================modules=========================================

    path('course/<int:pk>/modules/',ModuleCreateView.as_view()),
    path('modules/<int:pk>/',ModuleRetrieveUpdateDeleteView.as_view()),

    #=====================lessons===============================

    path('modules/<int:pk>/lessons/',LessonCreateView.as_view()),

    path('lessons/<int:pk>/',LessonRetrieveUpdateDeleteView.as_view()),




]
