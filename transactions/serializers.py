from .models import Category, Transaction
from rest_framework import serializers
from django.utils import timezone

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'type', 'description', 'user', 'created_at']

        read_only_fields = ['id', 'user', 'created_at']

    def validate_name(self,value): #field-level validation method for the 'name' field. It takes the value of the 'name' field as an argument and performs validation on it.
         if(len(value.strip()) < 3):  # strip() removes leading and trailing whitespace from the string.
             raise serializers.ValidationError("Category name must be at least 3 characters long.")

         return value
    #object level validation method for the serializer. It allows you to validate the entire object (in this case, the Category instance) based on multiple fields or conditions.
    def validate(self, data):
        user = self.context['request'].user

        # Get the updated values from the request.
        # If a field is not provided during PATCH, use its existing value.
        name = data.get(
            'name',
            self.instance.name if self.instance else None
        )

        category_type = data.get(
            'type',
            self.instance.type if self.instance else None
        )

        # Check if another category with the same name and type exists for this user.
        queryset = Category.objects.filter(
            user=user,
            name=name,
            type=category_type
        )

        # During updates, exclude the current category from the duplicate check.
        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        # Raise an error if another matching category is found.
        if queryset.exists():
            raise serializers.ValidationError(
                "Category with this name and type already exists."
            )

        return data


class TransactionSerializer(serializers.ModelSerializer):

    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.none())

    class Meta:
        model = Transaction
        fields = ['id', 'user', 'category', 'amount', 'transaction_date', 'description', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs) #super() is used to call the __init__ method of the parent class (ModelSerializer in this case). Here args and kwargs(data=request.data goes to kwargs.- context={'request': request} also goes to kwargs. are passed to the parent class's __init__ method, ensuring that the serializer is initialized correctly with any arguments provided during its instantiation.
        # Limit the category queryset to only those belonging to the authenticated user.
        user = self.context['request'].user
        self.fields['category'].queryset = Category.objects.filter(user=user)

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Transaction amount must be greater than zero.")
        return value

    def validate_category(self, value):
        user = self.context['request'].user

        # Ensure the category belongs to the user.
        #value = The actual Category model object selected by the request
        if value.user != user:
            raise serializers.ValidationError("The selected category does not belong to the authenticated user.")
        
        return value

    def validate_transaction_date(self, value):
        if value > timezone.localdate():  # Ensure the transaction date is not in the future.
            raise serializers.ValidationError("Transaction date cannot be in the future.")

        return value
