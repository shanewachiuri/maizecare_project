# Phase One: Serializers for data validation and representation

from rest_framework import serializers
from .models import CustomUser, DiseaseReport, TreatmentRecommendation

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ('id', 'email', 'username', 'full_name', 'role')
        read_only_fields = ('role',) # Role is set on creation by manager

class DiseaseReportSerializer(serializers.ModelSerializer):
    farmer_username = serializers.CharField(source='farmer.username', read_only=True)
    
    class Meta:
        model = DiseaseReport
        # Exclude location for general farmer view; handled by permission/custom view
        fields = ('id', 'farmer', 'farmer_username', 'image', 'upload_time', 
                  'ai_prediction', 'confidence', 'validation_status')
        read_only_fields = ('farmer', 'upload_time', 'ai_prediction', 'confidence', 'validation_status')


class DiseaseReportGeoSerializer(serializers.ModelSerializer):
    """
    A specialized serializer for Officers/Admins to view the sensitive 
    geospatial data (latitude/longitude).
    """
    farmer_id = serializers.IntegerField(source='farmer.id', read_only=True)
    
    class Meta:
        model = DiseaseReport
        fields = ('id', 'farmer_id', 'latitude', 'longitude', 'upload_time', 
                  'ai_prediction', 'confidence', 'validation_status')
        read_only_fields = fields # All read-only for officer view


class TreatmentRecommendationSerializer(serializers.ModelSerializer):
    class Meta:
        model = TreatmentRecommendation
        fields = ('disease_name', 'recommendation_swahili', 'recommendation_english')