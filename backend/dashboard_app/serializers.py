from rest_framework import serializers
from .models import Dataset, Dashboard, Widget, AnalysisResult
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']


class DatasetSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    
    class Meta:
        model = Dataset
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class WidgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Widget
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class DashboardSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    widgets = WidgetSerializer(many=True, read_only=True)
    
    class Meta:
        model = Dashboard
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class AnalysisResultSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    dataset = DatasetSerializer(read_only=True)
    
    class Meta:
        model = AnalysisResult
        fields = '__all__'
        read_only_fields = ['created_at']


class DatasetUploadSerializer(serializers.Serializer):
    file = serializers.FileField()
    name = serializers.CharField(max_length=200)
    description = serializers.CharField(required=False, allow_blank=True)


class AnalysisRequestSerializer(serializers.Serializer):
    analysis_type = serializers.ChoiceField(choices=AnalysisResult.ANALYSIS_TYPES)
    parameters = serializers.JSONField(required=False, default=dict)
