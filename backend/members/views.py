"""
API views for Member CRUD operations.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from .models import Member
from .serializers import MemberSerializer


class MemberViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Member CRUD.
    - List: paginated, searchable by name or insurance_id
    - Create, Retrieve, Update: standard
    - Destroy: soft delete (sets status to Inactive)
    """

    queryset = Member.objects.all()
    serializer_class = MemberSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ["first_name", "last_name", "insurance_id"]

    def destroy(self, request, *args, **kwargs):
        """Soft delete: deactivate member instead of removing from DB."""
        instance = self.get_object()
        instance.status = "Inactive"
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
