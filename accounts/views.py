from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework.views import APIView
from accounts.serializers import RegisterSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny #Allow unauthenticated users to register
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.permissions import IsAuthenticated
# Create your views here.

class RegisterView(APIView):
    permission_classes = [AllowAny] # AllowAny allow Registration must be accessible to users who don't already have an account or JWT token.
    def post(self, request): #APIView allows us to define HTTP methods such as get(), post(), put() and delete() as class methods
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid(): # The is_valid() method checks if the data provided in the request meets all the validation criteria defined in the RegisterSerializer. This includes field-level validations (like checking if the email is unique) and object-level validations (like ensuring that the password and confirm_password fields match). If the data is valid, it returns True; otherwise, it returns False and populates serializer.errors with details about what went wrong.
            user = serializer.save() # If the serializer is valid, it saves the new user instance to the database using the create() method defined in the RegisterSerializer. This method handles the creation of the user and ensures that the password is hashed before saving.
            return Response({'message': 'User registered successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        refresh_token = request.data.get('refresh')

        if not refresh_token:
            return Response(
                {"error": "Refresh token is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            token = RefreshToken(refresh_token)

            if str(token['user_id']) != str(request.user.id): # now Now both values are converted to strings before comparison.
                return Response(
                    {"error": "You cannot logout another user's session."},
                    status=status.HTTP_403_FORBIDDEN
                )
            
            #testing
            print(token['user_id'], type(token['user_id']))
            print(request.user.id, type(request.user.id))


           
            token.blacklist()

            return Response(
                {"message": "Logout successful"},
                status=status.HTTP_205_RESET_CONTENT
            )

        except TokenError:
            return Response(
                {"error": "Invalid or expired refresh token."},
                status=status.HTTP_400_BAD_REQUEST
            )


