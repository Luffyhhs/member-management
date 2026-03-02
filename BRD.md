# Member Management System - Business Requirements Document (BRD)

1. Backend (Python/Django + PostgreSQL)
• Build a RESTful API using Django and Django REST Framework (DRF).
• Use PostgreSQL as the primary database.
• Data Model: Create a Member model with at least the following fields:
  o First Name, Last Name
  o Insurance ID (Must be unique)
  o Date of Birth
  o Status (Active / Inactive)
• API Features:
  o Endpoints for Create, Read, Update, and Delete operations.
  o Soft Delete: The delete endpoint should deactivate the member (change status to inactive) rather than permanently removing the record from the database.
  o Search & Filter: Implement backend search functionality to find members by Name or Insurance ID.
  o Pagination: Implement pagination on the member listing endpoint to handle large datasets efficiently.
  o Validation: Ensure proper input data validation (e.g., unique Insurance ID) and return standard HTTP error codes with proper error messages.

2. Frontend (React.js)
• Build a responsive user interface using React.js.
• UI Features:
  o Member List View: A data table or list displaying members, supporting the backend pagination.
  o Search Bar: A text input that triggers the backend search by Name or Insurance ID.
  o Member Form: A modal or separate page to Create a new member and Edit an existing member.
  o Action Buttons: Options to Edit or Deactivate (Soft Delete) members from the list.
  o UX Handling: Implement proper "Loading..." states during API calls and display user-friendly error messages if an API request fails.

3. Infrastructure (Docker)
• Provide a docker-compose.yml file that containerizes the application.
• We should be able to run your entire stack (Backend, Frontend, and PostgreSQL database) using a single command: docker-compose up.
