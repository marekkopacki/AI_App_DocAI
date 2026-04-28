![Capgemini Logo](https://www.capgemini.com/wp-content/themes/capgemini2020/assets/images/logo.svg)

### Make it real.

---

1. Overview
The provided code is a Flask application that implements user registration, login, and access control using JWT (JSON Web Tokens). It uses SQLAlchemy for database operations and Flask-JWT-Extended for handling JWTs. The application has endpoints for registering users, logging in users, accessing the user's profile, and an admin-only endpoint.

2. Package/module name
The code is written as a standalone Python script (app_jwt.py) and does not belong to a specific package or module.

3. Class/file name
- File: app_jwt.py
  - Classes: User (a SQLAlchemy model for the user table), Logger (not explicitly defined but used for logging)

4. Detailed Documentation

Class: User
- Description: Represents a user with a username, hashed password, and role.
- Methods:
  1. verify_password(password: str) -> bool
    - Description: Verifies if the provided password matches the hashed password stored in the User object.
    - Parameters: password (str) - The password to be verified.
    - Return Values: Boolean indicating whether the password is correct.
    - Important Logic: Uses werkzeug.security.check_password_hash to securely compare hashed and provided passwords.

Function/Method: register()
- Description: Handles user registration by creating a new User object in the database.
- Parameters: None (receives data from the request's JSON payload)
- Return Values: JSON response with a message and status code.
- Important Logic:
  - Checks if the username already exists.
  - Hashes the provided password before storing it in the database.
  - Logs user registration information.

Function/Method: login()
- Description: Authenticates a user by checking the provided credentials and returns a JWT access token.
- Parameters: None (receives data from the request's JSON payload)
- Return Values: JSON response with a token or an error message and status code.
- Important Logic:
  - Queries the database for the user with the provided username.
  - Verifies the provided password using User.verify_password.
  - Generates a JWT access token if authentication is successful.
  - Logs user login information.

Function/Method: profile()
- Description: Returns the current user's profile information after verifying the JWT bearer token.
- Parameters: None
- Return Values: JSON response with the user's identity or an error message and status code.
- Important Logic:
  - Uses Flask-JWT-Extended's jwt_required decorator to verify the JWT bearer token.
  - Retrieves the current user's identity using get_jwt_identity.

Function/Method: admin()
- Description: Returns a welcome message for admin users after verifying the JWT bearer token and checking the user's role.
- Parameters: None
- Return Values: JSON response with a message or an error message and status code.
- Important Logic:
  - Uses Flask-JWT-Extended's jwt_required decorator to verify the JWT bearer token.
  - Checks if the user's role is 'admin' before allowing access to the endpoint.

5. Pseudo Code
```
// Class: User

// Method: verify_password(password)
  1. Compare the hashed password in the User object with the provided password using werkzeug.security.check_password_hash.
  2. Return a Boolean indicating whether the password is correct.

// Function/Method: register()
  1. Receive data from the request's JSON payload.
  2. Check if the username already exists in the database.
     - If it does, return a JSON response with "User exists" message and status code 400.
  3. Create a new User object with the provided username, hashed password, and role.
  4. Add the new user to the session and commit the changes to the database.
  5. Log user registration information.
  6. Return a JSON response with "Registered" message and status code 201.

// Function/Method: login()
  1. Receive data from the request's JSON payload.
  2. Query the database for the user with the provided username.
     - If the user does not exist, return a JSON response with "Invalid credentials" message and status code 401.
  3. Verify the provided password using User.verify_password.
     - If the password is incorrect, return a JSON response with "Invalid credentials" message and status code 401.
  4. Generate a JWT access token with the user's username and role.
  5. Log user login information.
  6. Return a JSON response with the generated token.

// Function/Method: profile()
  1. Verify the JWT bearer token using Flask-JWT-Extended's jwt_required decorator.
  2. Retrieve the current user's identity from the JWT claim.
  3. Return a JSON response with the user's identity.

// Function/Method: admin()
  1. Verify the JWT bearer token using Flask-JWT-Extended's jwt_required decorator.
  2. Check if the current user's role is 'admin'.
     - If not, return a JSON response with "Forbidden" message and status code 403.
  3. Return a JSON response with "Welcome admin" message.
```