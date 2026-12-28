from django.shortcuts import render

from budgets.models import Budget
from budgets.serializers import BudgetSerializer
from rest_framework import viewsets, permissions

# Create your views here.
class BudgetViewSet(viewsets.ModelViewSet):
     queryset = Budget.objects.all()
     serializer_class = BudgetSerializer
     permission_classes = [permissions.IsAuthenticated]

     def get_queryset(self):
         return Budget.objects.filter(user=self.request.user)

     def perform_create(self, serializer):
         serializer.save(user=self.request.user)