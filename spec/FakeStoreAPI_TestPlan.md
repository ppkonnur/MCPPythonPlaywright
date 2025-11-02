# Fake Store API Test Plan

## Overview
This test plan covers the REST API endpoints provided by [Fake Store API](https://fakestoreapi.com/), including Products, Carts, Users, and Auth resources. It includes both positive and negative test cases for each endpoint.

---

## 1. Products

### Endpoints
- `GET /products` - List all products
- `GET /products/{id}` - Get product by ID
- `POST /products` - Add a new product
- `PUT /products/{id}` - Update a product
- `DELETE /products/{id}` - Delete a product

### Positive Tests
- Retrieve all products (expect 200 OK, valid product list)
- Retrieve product by valid ID (expect 200 OK, valid product data)
- Add product with valid data (expect 201 Created, product returned)
- Update product with valid ID and data (expect 200 OK, updated product)
- Delete product with valid ID (expect 200 OK or 204 No Content)

### Negative Tests
- Retrieve product with invalid/nonexistent ID (expect 404 Not Found)
- Add product with missing/invalid fields (expect 400 Bad Request)
- Update product with invalid ID (expect 404 Not Found)
- Delete product with invalid ID (expect 404 Not Found)

---

## 2. Carts

### Endpoints
- `GET /carts` - List all carts
- `GET /carts/{id}` - Get cart by ID
- `POST /carts` - Add a new cart
- `PUT /carts/{id}` - Update a cart
- `DELETE /carts/{id}` - Delete a cart

### Positive Tests
- Retrieve all carts (expect 200 OK, valid cart list)
- Retrieve cart by valid ID (expect 200 OK, valid cart data)
- Add cart with valid user and products (expect 201 Created)
- Update cart with valid ID and data (expect 200 OK)
- Delete cart with valid ID (expect 200 OK or 204 No Content)

### Negative Tests
- Retrieve cart with invalid/nonexistent ID (expect 404 Not Found)
- Add cart with missing/invalid fields (expect 400 Bad Request)
- Update cart with invalid ID (expect 404 Not Found)
- Delete cart with invalid ID (expect 404 Not Found)

---

## 3. Users

### Endpoints
- `GET /users` - List all users
- `GET /users/{id}` - Get user by ID
- `POST /users` - Add a new user
- `PUT /users/{id}` - Update a user
- `DELETE /users/{id}` - Delete a user

### Positive Tests
- Retrieve all users (expect 200 OK, valid user list)
- Retrieve user by valid ID (expect 200 OK, valid user data)
- Add user with valid data (expect 201 Created)
- Update user with valid ID and data (expect 200 OK)
- Delete user with valid ID (expect 200 OK or 204 No Content)

### Negative Tests
- Retrieve user with invalid/nonexistent ID (expect 404 Not Found)
- Add user with missing/invalid fields (expect 400 Bad Request)
- Update user with invalid ID (expect 404 Not Found)
- Delete user with invalid ID (expect 404 Not Found)

---

## 4. Auth (Login)

### Endpoint
- `POST /auth/login` - Authenticate user and get JWT token

### Positive Tests
- Login with valid username and password (expect 200 OK, JWT token returned)

### Negative Tests
- Login with invalid username/password (expect 401 Unauthorized)
- Login with missing fields (expect 400 Bad Request)

---

## General Negative Tests
- Send requests with unsupported HTTP methods (expect 405 Method Not Allowed)
- Send requests with malformed JSON (expect 400 Bad Request)
- Test rate limiting or abuse scenarios (expect 429 Too Many Requests or similar)

---

## Notes
- All endpoints should be tested for correct status codes, response structure, and error messages.
- Security tests (e.g., SQL injection, XSS) are not applicable as this is a mock API, but basic input validation should be checked.
- Test plan should be updated if the API documentation changes.

---

**End of Test Plan**
