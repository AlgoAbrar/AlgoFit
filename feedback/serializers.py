from rest_framework import serializers
from .models import Feedback
from classes.serializers import FitnessClassSerializer

class FeedbackSerializer(serializers.ModelSerializer):
    member_email = serializers.CharField(source='member.email', read_only=True)
    fitness_class_name = serializers.CharField(source='fitness_class.name', read_only=True)

    class Meta:
        model = Feedback
        fields = '__all__'
        read_only_fields = ('member', 'created_at')
