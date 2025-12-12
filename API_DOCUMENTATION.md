# API Documentation

## Base URL
`/` (development)  
Auth routes are prefixed with `/auth`.

## Authentication
JWT bearer tokens are required for protected endpoints.  
Header:
```
Authorization: Bearer <access_token>
```

## Endpoints

### POST /auth/signup
Create a new user.

Request Body:
```json
{
  "email": "user@example.com",
  "username": "testuser",
  "password": "strongpassword"
}
```
Responses:
- 200 OK
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "testuser",
  "is_active": true,
  "created_at": "2025-01-01T12:00:00Z"
}
```
- 400 Bad Request
```json
{ "detail": "Email already registered" }
```
- 422 Validation Error (schema validation)

### POST /auth/login
Authenticate with email and password.

Request Body:
```json
{
  "email": "user@example.com",
  "password": "strongpassword"
}
```
Responses:
- 200 OK
```json
{
  "access_token": "<jwt>",
  "token_type": "bearer"
}
```
- 404 Not Found
```json
{ "detail": "User not found" }
```
- 401 Unauthorized
```json
{ "detail": "Invalid credentials" }
```

### GET /auth/verify-token
Verify a JWT token.  
Headers:
```
Authorization: Bearer <token>
```
Responses:
- 200 OK
```json
{ "valid": true, "user_id": 1 }
```
- 401 Unauthorized
```json
{ "status": "error", "detail": "Invalid or expired token" }
```

### GET /auth/profile
Get the authenticated user's profile.  
Headers:
```
Authorization: Bearer <token>
```
Responses:
- 200 OK
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "testuser",
  "is_active": true,
  "created_at": "2025-01-01T12:00:00Z"
}
```
- 401 Unauthorized
```json
{ "status": "error", "detail": "Invalid or expired token" }
```
- 404 Not Found
```json
{ "detail": "User not found" }
```

### PUT /auth/profile
Update the authenticated user's profile.  
Headers:
```
Authorization: Bearer <token>
```
Request Body (all fields optional):
```json
{
  "email": "new@example.com",
  "username": "newname",
  "password": "newstrongpass"
}
```
Responses:
- 200 OK
```json
{
  "id": 1,
  "email": "new@example.com",
  "username": "newname",
  "is_active": true,
  "created_at": "2025-01-01T12:00:00Z"
}
```
- 400 Bad Request
```json
{ "detail": "Email already in use" }
```
- 401 Unauthorized
```json
{ "status": "error", "detail": "Invalid or expired token" }
```
- 422 Validation Error (schema rules)

## Schemas
- Signup: `UserCreate` (email, username, password)
- Login: `LoginRequest` (email, password)
- Token: `TokenResponse` (access_token, token_type)
- Profile Response: `UserResponse`
- Profile Update: `UserUpdateOptional` (optional email, username, password)

## Error Examples
- Invalid token:
```json
{ "status": "error", "detail": "Invalid or expired token" }
```
- Validation error:
```json
{ "status": "validation_error", "errors": [ ... ] }
```

