"""
Serializers for Member API.
"""
from rest_framework import serializers
from .models import Member


class MemberSerializer(serializers.ModelSerializer):
    """Serializer for Member model with validation."""

    class Meta:
        model = Member
        fields = ["id", "first_name", "last_name", "insurance_id", "date_of_birth", "status"]

    def validate_insurance_id(self, value):
        """Ensure insurance_id is unique (excluding current instance on update)."""
        qs = Member.objects.filter(insurance_id__iexact=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError(
                "A member with this Insurance ID already exists."
            )
        return value
