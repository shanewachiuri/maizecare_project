# Phase One: API Routes
from rest_framework.routers import DefaultRouter
from .views import DiseaseReportViewSet, TreatmentRecommendationViewSet

router = DefaultRouter()
router.register(r'reports', DiseaseReportViewSet)
router.register(r'recommendations', TreatmentRecommendationViewSet)

urlpatterns = router.urls