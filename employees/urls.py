from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employee', views.EmployeeViewSet)

urlpatterns = [
    path('', include(router.urls)),
]