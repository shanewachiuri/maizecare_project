# Phase One: Custom Permissions for Role-Based Access Control (RBAC)

from rest_framework import permissions

class IsOfficerOrAdmin(permissions.BasePermission):
    """
    Custom permission to only allow Agricultural Officers and Admins to see 
    sensitive data (like the raw location reports).
    """
    message = 'Access denied. You must be an Agricultural Officer or Admin to perform this action.'

    def has_permission(self, request, view):
        # Read permissions are allowed to all logged-in users,
        # but object-level permissions (below) handle sensitive data access.
        if request.user and request.user.is_authenticated:
            return request.user.is_officer_or_admin or request.user.is_superuser
        return False

class IsOwnerOrOfficerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to allow:
    1. Full access (create/update/delete) for the report owner (farmer).
    2. Read-only access for Officers/Admins.
    """

    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any user (GET, HEAD, OPTIONS).
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to the owner of the report.
        return obj.farmer == request.user