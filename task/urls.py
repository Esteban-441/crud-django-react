from rest_framework import routers
from django.urls import path, include
from .views import TaskViewset
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView


router = routers.DefaultRouter()
router.register(r'tasks', TaskViewset, 'tasks')
urlpatterns = [
    path('api/v1/', include(router.urls)),
    path('api/schema', SpectacularAPIView.as_view(), name='schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name = 'schema'), name = 'swagger-ui')
]