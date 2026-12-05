from django.shortcuts import render
from rest_framework.permissions import DjangoModelPermissions, IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .models import Manga
from .serializers import MangaSerializer


class MangaViewSet(ModelViewSet):
    queryset = Manga.objects.select_related("genre").all()
    serializer_class = MangaSerializer
    permission_classes = (IsAuthenticated, DjangoModelPermissions)


def api_explorer(request):
    return render(request, "catalogo/api_explorer.html")
