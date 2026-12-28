from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password # For password strength, Django already provides password validators through AUTH_PASSWORD_VALIDATORS.

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password]) #It means that the password field will be used for input (writing) but will not be included in the serialized output (reading). This is important for security reasons, as you typically don't want to expose passwords in API responses.
    confirm_password = serializers.CharField(write_only=True) #confirm_password is not a field in Django's built-in User model.Therefore, you need to explicitly declare it in your serializer.

    class Meta:
        model = User
        fields = ['username', 'email', 'password','confirm_password']

     #no need to validate username as Django's User model already has a unique constraint on the username field, which means that it will automatically raise an error if you try to create a user with a duplicate username.
   
    def validate_email(self, value): #field-level validation method for the 'email' field. It takes the value of the 'email' field as an argument and performs validation on it.(This email validation is not provided by Django's built-in User model, so you need to implement it in your serializer.)
        if User.objects.filter(email__iexact=value).exists(): #checks if a user with the provided email already exists in the database. Here we used iexact to perform a case-insensitive match, so "email@example.com" and "EMAIL@EXAMPLE.COM" would be considered the same.
            raise serializers.ValidationError("Email is already in use.") #If a user with the same email is found, it raises a ValidationError with the message "Email is already in use."
        return value

    def validate(self, validated_data): # Password matching is an object-level validation because we're comparing two fields.
        # Check if passwords match
        if validated_data['password'] != validated_data['confirm_password']:
            raise serializers.ValidationError({'confirm_password': 'Passwords do not match.'})

        return validated_data

    def create(self, validated_data):
        # Remove confirm_password from validated_data
        validated_data.pop('confirm_password', None)
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user