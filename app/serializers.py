from rest_framework import serializers
from .models import (
    Assets,
    Projects,
    Asset_Groups,
    Asset_Group_Actions,
    Asset_Dependencies,
)


class ProjectsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projects
        fields = "__all__"


class AssetGroupsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asset_Groups
        fields = "__all__"


class AssetGroupActionsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asset_Group_Actions
        fields = "__all__"


class AssetsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assets
        fields = "__all__"


class AssetDependencyiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asset_Dependencies
        fields = "__all__"
