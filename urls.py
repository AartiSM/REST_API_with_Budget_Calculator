from django.urls import path
from .views import BudgetAPIView

urlpatterns = [
    path('budget/', BudgetAPIView.as_view(), name='budget'),
]

