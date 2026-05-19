from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from courses.views import (
    BranchViewSet, SubjectViewSet, StudentViewSet, StudentGroupViewSet,
    LessonViewSet, AttendanceViewSet, SubscriptionPlanViewSet, StudentSubscriptionViewSet
)

router = DefaultRouter()

router.register(r'branches', BranchViewSet, basename='branch')
router.register(r'subjects', SubjectViewSet, basename='subject')
router.register(r'students', StudentViewSet, basename='student')
router.register(r'groups', StudentGroupViewSet, basename='studentgroup')
router.register(r'lessons', LessonViewSet, basename='lesson')
router.register(r'attendance', AttendanceViewSet, basename='attendance')
router.register(r'plans', SubscriptionPlanViewSet, basename='plan')
router.register(r'subscriptions', StudentSubscriptionViewSet, basename='subscription')

urlpatterns = [
    path('', include('core.urls')),
    path('admin/', admin.site.urls),
    
    path('api/', include(router.urls)),
    
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]