from rest_framework import serializers
from .models import FitnessClass, ClassBooking, Attendance

class FitnessClassSerializer(serializers.ModelSerializer):
    instructor_name = serializers.CharField(source='instructor.email', read_only=True)

    class Meta:
        model = FitnessClass
        fields = '__all__'


class ClassBookingSerializer(serializers.ModelSerializer):
    member_email = serializers.CharField(source='member.email', read_only=True)
    class Meta:
        model = ClassBooking
        fields = '__all__'
        read_only_fields = ('member', 'booked_at')


class AttendanceSerializer(serializers.ModelSerializer):
    member_email = serializers.CharField(source='member.email', read_only=True)
    class Meta:
        model = Attendance
        fields = '__all__'
