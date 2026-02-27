from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import MagazineViewSet

router = DefaultRouter()
router.register("magazines", MagazineViewSet, basename="magazine")

urlpatterns = [
    path("", include(router.urls)),
]

