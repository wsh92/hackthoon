# Security Audit Report

## Issues Found

### CRITICAL

#### 1. No Authentication Scheme Defined
- **Location**: Root-level `security` and `components/securitySchemes` sections were completely absent.
- **Impact**: Without a defined security scheme, API consumers and code generators cannot enforce authentication. Any endpoint could be called without credentials.
- **Fix**: Added `BearerAuth` (JWT) security scheme in `components/securitySchemes` and applied it globally and per-endpoint.

#### 2. Password Exposed in API Responses
- **Location**: `/api/Auth/Login` used `UserModel` (which includes `password`) as both request AND response schema.
- **Impact**: Passwords could be returned to clients in API responses, leading to credential exposure in logs, browser history, and network traces.
- **Fix**: Split into separate `LoginRequest` (accepts credentials) and `LoginResponse` (returns token + user info, never password).

#### 3. Missing Authentication on Sensitive Endpoints
- **Location**: `/api/User/GetAvailableFunds`, `/api/User/ProfileImage`, `/api/PortalSearch/Index`
- **Impact**: Account balance and profile data accessible without authentication.
- **Fix**: Added `security: [{"BearerAuth": []}]` and `401` responses to all sensitive endpoints.

### HIGH

#### 4. IDOR (Insecure Direct Object Reference) Vulnerabilities
- **Location**: `/api/Store/GetHistory?username=`, `/api/Transaction/GetTransactionHistory?userName=`, `/api/User/GetAvailableFunds?user=`, `/api/User/ProfileImage?user=`
- **Impact**: Any authenticated user could pass another user's username and access their data (purchase history, transaction history, balance, profile image).
- **Fix**: Removed user-controlled query parameters for own-data endpoints. Server must derive the user identity from the JWT token. Added `403` responses and documentation noting IDOR prevention requirements.

#### 5. No Input Validation Constraints
- **Location**: All request schemas (search strings, passwords, amounts, IDs)
- **Impact**: SQL injection via unvalidated search strings, buffer overflow via unbounded inputs, negative transaction amounts enabling fund theft, DoS via extremely large payloads.
- **Fix**: Added `minLength`, `maxLength`, `minimum`, `maximum`, and `pattern` constraints to all input fields.

#### 6. Client-Controlled Price in Purchase Request
- **Location**: `BuyProductReq` schema contained a `price` field.
- **Impact**: Client could submit an arbitrary price (e.g., $0.01) to purchase items at a discount.
- **Fix**: Removed `price` from `BuyProductReq`. Price must be determined server-side from the product catalog.

### MEDIUM

#### 7. Logout Endpoint Used GET Method
- **Location**: `/api/Auth/Logout` was a GET request.
- **Impact**: Logout could be triggered via CSRF (e.g., `<img src="/api/Auth/Logout">`) or by link prefetching.
- **Fix**: Changed to POST method.

#### 8. No Rate Limiting Indicated
- **Location**: `/api/Auth/Login`, `/api/Auth/Register`, `/api/Auth/PasswordRecovery`
- **Impact**: Brute-force attacks on login, mass account creation, email bombing via password recovery.
- **Fix**: Added `429 Too Many Requests` response to authentication and public-facing endpoints.

#### 9. User Enumeration via Password Recovery
- **Location**: `/api/Auth/PasswordRecovery` previously returned `400` for invalid users.
- **Impact**: Attackers can enumerate valid usernames by observing different responses.
- **Fix**: Documented that endpoint must always return `200` regardless of whether username exists.

#### 10. Mixed Request/Response Models (Information Leakage)
- **Location**: `UserModel` schema contained sensitive fields (`cookie`, `token`, `password`, `userRight`, `accountNumber`) used in both directions.
- **Impact**: Internal implementation details and sensitive data could leak to clients.
- **Fix**: Created purpose-specific schemas: `LoginRequest`, `LoginResponse`, `RegisterRequest`, `PasswordRecoveryRequest`, `PasswordResetRequest`.

### LOW

#### 11. Missing `required` Markers on Request Bodies
- **Location**: All request body schemas.
- **Impact**: API accepts incomplete requests, leading to undefined server behavior.
- **Fix**: Added `required` arrays to all request schemas.

#### 12. Profile Image URL Not Validated
- **Location**: `NewImageModel.imageUrl` had no format constraint.
- **Impact**: SSRF if server fetches the URL, or XSS if rendered without sanitization.
- **Fix**: Added `format: uri` and `maxLength: 2000` constraints, documented HTTPS requirement.

## Recommendations for Server Implementation

1. **CORS**: Restrict `Access-Control-Allow-Origin` to specific trusted domains only. Never use `*` on authenticated endpoints.
2. **SQL Injection**: Use parameterized queries/ORM for all database access, especially for search endpoints (`/api/PortalSearch/Index`, `/api/Search/FindUser`).
3. **Password Hashing**: Store passwords using bcrypt/argon2id with appropriate work factors.
4. **Token Management**: Use short-lived JWTs (15 min) with refresh tokens. Implement token revocation on logout.
5. **Audit Logging**: Log all admin operations, failed login attempts, and sensitive data access.
6. **HTTPS Only**: Enforce TLS in production; set `Strict-Transport-Security` header.
7. **Security Headers**: Add `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Content-Security-Policy`.
