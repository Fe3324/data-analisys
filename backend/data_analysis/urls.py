from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DataAnalysisViewSet

router = DefaultRouter()
router.register(r'', DataAnalysisViewSet, basename='data-analysis')

urlpatterns = [
    path('', include(router.urls)),
]
