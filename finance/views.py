from rest_framework import viewsets, filters
from rest_framework.views import APIView
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Sum

from .models import Transaction
from .serializers import TransactionSerializer
from .permissions import IsAdminOrReadOnlyAnalyst, CanViewDashboard


class TransactionViewSet(viewsets.ModelViewSet):
    """
    Automatically handles GET, POST, PUT, PATCH, and DELETE.
    """
    queryset = Transaction.objects.all().order_by('-date', '-created_at')
    serializer_class = TransactionSerializer
    permission_classes = [IsAdminOrReadOnlyAnalyst]

    # Enable filtering (e.g., ?transaction_type=INCOME) and searching (e.g., ?search=lunch)
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['transaction_type', 'category']
    search_fields = ['notes', 'category']

    def perform_create(self, serializer):
        # When an Admin creates a record, automatically attach their user ID to it
        serializer.save(user=self.request.user)


class DashboardSummaryView(APIView):
    """
    Returns aggregated financial data for the dashboard.
    """
    permission_classes = [CanViewDashboard]

    def get(self, request):
        qs = Transaction.objects.all()

        # Calculate Income and Expenses
        totals = qs.values('transaction_type').annotate(total_amount=Sum('amount'))

        total_income = 0
        total_expense = 0
        for item in totals:
            if item['transaction_type'] == 'INCOME':
                total_income = item['total_amount']
            elif item['transaction_type'] == 'EXPENSE':
                total_expense = item['total_amount']

        # Calculate expenses grouped by category
        category_totals = qs.filter(transaction_type='EXPENSE').values('category').annotate(
            total=Sum('amount')
        ).order_by('-total')

        # Get the 5 most recent transactions
        recent_activity = qs.order_by('-date', '-created_at')[:5].values(
            'id', 'amount', 'transaction_type', 'category', 'date'
        )

        return Response({
            'total_income': total_income,
            'total_expenses': total_expense,
            'net_balance': total_income - total_expense,
            'expense_by_category': category_totals,
            'recent_activity': recent_activity
        })