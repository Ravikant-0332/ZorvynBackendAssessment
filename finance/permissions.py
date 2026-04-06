from rest_framework import permissions


class IsAdminOrReadOnlyAnalyst(permissions.BasePermission):
    """
    Admins have full access (Create, Update, Delete).
    Analysts can only read (GET).
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method in permissions.SAFE_METHODS:  # GET, HEAD, OPTIONS
            return request.user.role in ['ADMIN', 'ANALYST']

        return request.user.role == 'ADMIN'


class CanViewDashboard(permissions.BasePermission):
    """All authenticated roles can view the dashboard."""

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)