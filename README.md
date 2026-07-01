# BankWeb API

A banking web application API providing transaction management, user management, store operations, and admin functionality.

## API Documentation

The OpenAPI 3.0 specification for this API is available in [`openapi.json`](./openapi.json).

## Security Notes

- All authenticated endpoints require a valid Bearer (JWT) token in the `Authorization` header.
- Admin endpoints (`/api/Admin/*`, `/api/AdminStore/*`) require admin-level privileges.
- User passwords are never returned in API responses.
- Input validation constraints (length, format, range) are enforced on all request fields.
- CORS should be configured to allow only trusted origins in production.
