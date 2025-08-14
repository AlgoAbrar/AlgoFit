from rest_framework import serializers
from .models import MembershipPlan, Subscription

class MembershipPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = MembershipPlan
        fields = '__all__'


class SubscriptionSerializer(serializers.ModelSerializer):
    plan = MembershipPlanSerializer(read_only=True)
    plan_id = serializers.PrimaryKeyRelatedField(
        queryset=MembershipPlan.objects.all(), write_only=True, source='plan'
    )

    class Meta:
        model = Subscription
        fields = ('id', 'user', 'plan', 'plan_id', 'start_date', 'end_date', 'active')
        read_only_fields = ('user', 'start_date', 'active')
