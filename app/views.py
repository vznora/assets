from django.shortcuts import render
from rest_framework import viewsets
from .models import (
    Projects,
    Asset_Groups,
    Asset_Group_Actions,
    Assets,
    Asset_Dependencies,
)
from .serializers import (
    ProjectsSerializer,
    AssetGroupsSerializer,
    AssetGroupActionsSerializer,
    AssetsSerializer,
    AssetDependencyiesSerializer,
)

# Create your views here.


class ProjectsViewSet(viewsets.ModelViewSet):
    queryset = Projects.objects.all()
    serializer_class = ProjectsSerializer


class AssetGroupsViewSet(viewsets.ModelViewSet):
    queryset = Asset_Groups.objects.all()
    serializer_class = AssetGroupsSerializer


class AssetGroupActionsViewSet(viewsets.ModelViewSet):
    queryset = Asset_Group_Actions.objects.all()
    serializer_class = AssetGroupActionsSerializer


class AssetsViewSet(viewsets.ModelViewSet):
    queryset = Assets.objects.all()
    serializer_class = AssetsSerializer


class AssetDependenciesViewSet(viewsets.ModelViewSet):
    queryset = Asset_Dependencies.objects.all()
    serializer_class = AssetDependencyiesSerializer
