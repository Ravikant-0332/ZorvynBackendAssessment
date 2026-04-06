from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TransactionViewSet, DashboardSummaryView

# The DefaultRouter automatically generates all the CRUD routes for the ViewSet
# (e.g., GET /transactions/, POST /transactions/, GET /transactions/<id>/, etc.)
router = DefaultRouter()
router.register(r'transactions', TransactionViewSet, basename='transaction')

urlpatterns = [
    # Dashboard route must go before the router to prevent URL conflicts
    path('dashboard/summary/', DashboardSummaryView.as_view(), name='dashboard-summary'),
    path('', include(router.urls)),
]