from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DatasetViewSet, DashboardViewSet, WidgetViewSet, AnalysisResultViewSet

router = DefaultRouter()
router.register(r'datasets', DatasetViewSet, basename='dataset')
router.register(r'dashboards', DashboardViewSet, basename='dashboard')
router.register(r'widgets', WidgetViewSet, basename='widget')
router.register(r'analysis-results', AnalysisResultViewSet, basename='analysis-result')

urlpatterns = [
    path('', include(router.urls)),
]
