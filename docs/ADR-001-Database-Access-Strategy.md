
# ADR-001: Database Access Strategy

## 1. Status
Accepted

## 2. Context
The Employee and Task Management System (ETMS) requires database operations to manage employees, projects, and tasks.

## 3. Decision
We decided to use Django ORM for database operations.

## 4. Alternatives Considered
- Raw SQL Queries
- Django ORM

## 5. Reason for Decision
- Easy to read and maintain.
- Integrates with Django models.
- Supports database queries without writing SQL manually.
- Provides built-in query capabilities.

## 6. Consequences

### Positive
- Improved code readability.
- Easier database management.
- Better maintainability.

### Negative
- Complex queries may require optimization.
- Developers should monitor unnecessary database queries.
