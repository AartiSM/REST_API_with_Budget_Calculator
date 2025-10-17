from django.db import models

class Budget(models.Model):
    income = models.FloatField()
    expenses = models.JSONField()  # Store multiple expense items
    balance = models.FloatField(blank=True, null=True)
    savings_percentage = models.FloatField(blank=True, null=True)

    def save(self, *args, **kwargs):
        total_expenses = sum(self.expenses.values()) if self.expenses else 0
        self.balance = self.income - total_expenses
        self.savings_percentage = (self.balance / self.income * 100) if self.income > 0 else 0
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Budget: Income {self.income}, Balance {self.balance}"
