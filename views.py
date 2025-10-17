from rest_framework import generics
from .models import Budget
from .serializers import BudgetSerializer

class BudgetAPIView(generics.ListCreateAPIView):
    queryset = Budget.objects.all()
    serializer_class = BudgetSerializer
