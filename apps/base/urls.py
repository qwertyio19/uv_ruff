from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.base.views import TaskView


router = DefaultRouter()
router.register(r'tasks', TaskView, basename='tasks')


urlpatterns = [
    path('', include(router.urls)),
]
