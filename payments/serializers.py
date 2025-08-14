from rest_framework import serializers
from .models import Payment
from memberships.serializers import SubscriptionSerializer

class PaymentSerializer(serializers.ModelSerializer):
    member_email = serializers.CharField(source='member.email', read_only=True)
    subscription_plan = serializers.CharField(source='subscription.plan.name', read_only=True)

    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ('member', 'paid_at', 'status', 'transaction_id')
