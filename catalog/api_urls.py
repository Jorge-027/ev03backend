from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .api_views import MangaViewSet, api_explorer

app_name = "api"

router = DefaultRouter()
router.register("mangas", MangaViewSet, basename="manga")

urlpatterns = [
    path("explorador/", api_explorer, name="explorador"),
    path("", include(router.urls)),
]
