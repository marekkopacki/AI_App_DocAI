![Capgemini Logo](https://www.capgemini.com/wp-content/themes/capgemini2020/assets/images/logo.svg)

### Make it real.

---

1. Overview
The provided code is a Flask application that implements user authentication functionality. It includes classes for user management (User), authentication services (AuthService), and app controllers (AppController). The application provides endpoints for user registration, login, logout, and accessing the current user's profile.

2. Package/module name
The code is written in Python and uses the Flask framework. There are no specific package or module names defined in the code.

3. Class/file name
- File: app.py
  - Classes: User, AuthService, AppController

4. Detailed Documentation

Class: User
- Description: Represents a user with a username and hashed password.
- Methods:
  1. verify_password(password: str) -> bool
    - Description: Verifies if the provided password matches the hashed password stored in the User object.
    - Parameters: password (str) - The password to be verified.
    - Return Values: Boolean indicating whether the password is correct.
    - Important Logic: Uses werkzeug.security.check_password_hash to securely compare hashed and provided passwords.

Class: AuthService
- Description: Handles user registration, authentication, and session management.
- Methods:
  1. register(username: str, password: str) -> bool
    - Description: Registers a new user if the username does not already exist.
    - Parameters: username (str), password (str) - The credentials for the new user.
    - Return Values: Boolean indicating whether registration was successful.
    - Important Logic: Checks if the username is already registered and hashes the password before storing it.
  2. authenticate(username: str, password: str) -> bool
    - Description: Authenticates a user by checking the provided credentials.
    - Parameters: username (str), password (str) - The credentials to be authenticated.
    - Return Values: Boolean indicating whether authentication was successful.
    - Important Logic: Uses User.verify_password to securely compare hashed and provided passwords.
  3. get_user(username: str) -> User
    - Description: Retrieves a user object from the pseudo-database.
    - Parameters: username (str) - The username of the user to retrieve.
    - Return Values: User object or None if the user does not exist.

Class: AppController
- Description: Implements the application's controller logic using the AuthService.
- Methods:
  1. register_user(username, password) -> bool
    - Description: Registers a new user through the AuthService.
    - Parameters: username (str), password (str) - The credentials for the new user.
    - Return Values: Boolean indicating whether registration was successful.
  2. login_user(username, password) -> bool
    - Description: Logs in a user through the AuthService and sets the session.
    - Parameters: username (str), password (str) - The credentials to be authenticated.
    - Return Values: Boolean indicating whether authentication was successful.
  3. current_user() -> str
    - Description: Retrieves the currently logged-in user's username from the session.
    - Parameters: None
    - Return Values: The username of the currently logged-in user or None if not logged in.

4. Pseudo Code
```
// Class: AppController

// Method: register_user(username, password)
  1. Call auth_service.register(username, password)
  2. If registration is successful, return a JSON response with "Konto utworzone" message and status code 201
  3. Otherwise, return a JSON response with "Użytkownik już istnieje" message and status code 400

// Method: login_user(username, password)
  1. Call auth_service.authenticate(username, password)
  2. If authentication is successful, set session["username"] to the provided username and return a JSON response with "Zalogowano pomyślnie" message
  3. Otherwise, return a JSON response with "Błędne dane logowania" message and status code 401

// Method: current_user()
  1. Retrieve the value of session.get("username")
  2. If no username is found in the session, return None
  3. Otherwise, return the username as a string

// Flask App
  1. Create a Flask app instance
  2. Set the secret key for the app
  3. Initialize auth_service and controller instances
  4. Define routes for registration, login, logout, and profile access
     - For each route, handle incoming requests and return appropriate JSON responses based on the logic defined in AppController methods
  5. Run the Flask app in debug mode if the script is executed directly
```