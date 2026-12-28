from rest_framework import serializers
from transactions.models import Category
from .models import Budget

class BudgetSerializer(serializers.ModelSerializer):

    category = serializers.PrimaryKeyRelatedField(
    queryset=Category.objects.none()
)
    class Meta:
        model = Budget
        fields = ['id', 'user', 'category', 'amount', 'month', 'year', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        user = self.context['request'].user
        self.fields['category'].queryset = Category.objects.filter(user=user)

#field level validation method.

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Budget amount must be greater than zero.")
        return value

    def validate_category(self, value):
        user = self.context['request'].user # Get the authenticated user from the request context.

        # Ensure the category belongs to the user.
        if value.user != user: # value is the actual Category model instance, not just its ID.
            raise serializers.ValidationError("The selected category does not belong to the authenticated user.")

        if value.type != 'expense':
            raise serializers.ValidationError("Budgets can only be set for expense categories.")
        
        return value

    def validate_month(self, value):
        if value < 1 or value > 12:
            raise serializers.ValidationError("Month must be between 1 and 12.")
        return value