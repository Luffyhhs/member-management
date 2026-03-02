"""
Seed database with sample members for testing.
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from members.models import Member


class Command(BaseCommand):
    help = "Seed database with sample members"

    def handle(self, *args, **options):
        members = [
            {"first_name": "John", "last_name": "Smith", "insurance_id": "INS001", "date_of_birth": "1990-05-15", "status": "Active"},
            {"first_name": "Jane", "last_name": "Doe", "insurance_id": "INS002", "date_of_birth": "1985-08-22", "status": "Active"},
            {"first_name": "Robert", "last_name": "Johnson", "insurance_id": "INS003", "date_of_birth": "1978-12-03", "status": "Inactive"},
            {"first_name": "Emily", "last_name": "Williams", "insurance_id": "INS004", "date_of_birth": "1992-03-10", "status": "Active"},
            {"first_name": "Michael", "last_name": "Brown", "insurance_id": "INS005", "date_of_birth": "1980-07-28", "status": "Active"},
        ]
        for m in members:
            obj, created = Member.objects.update_or_create(
                insurance_id=m["insurance_id"], defaults=m
            )
            self.stdout.write(f"{'Created' if created else 'Updated'}: {obj}")
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(members)} members"))
