"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'), #Accepts username and password; returns access and refresh tokens and TokenObtainPairView is a built-in view provided by the Simple JWT package that handles the process of obtaining a pair of JSON Web Tokens (JWTs) for authentication. When a user sends a POST request to this endpoint with their username and password, the view validates the credentials and, if they are correct, generates and returns an access token and a refresh token. The access token is used for authenticating subsequent requests to protected endpoints, while the refresh token can be used to obtain a new access token when the original one expires.
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'), #Accepts a refresh token and returns a new access token if the refresh token is valid
    path('api/', include('transactions.urls')),
    path('api/', include('accounts.urls')),
    path('api/', include('budgets.urls')),
]
