![Capgemini Logo](https://www.capgemini.com/wp-content/themes/capgemini2020/assets/images/logo.svg)

### Make it real.

---


### Capgemini Logo

![Capgemini Logo](https://www.capgemini.com/wp-content/themes/capgemini2020/assets/images/logo.svg)

### Uczyń to rzeczywistością.

---

1. Przegląd
Dostarczony kod to aplikacja Flask implementująca funkcjonalność uwierzytelniania użytkowników. Obejmuje klasy do zarządzania użytkownikami (User), usług autoryzacji (AuthService) oraz kontrolerów aplikacji (AppController). Aplikacja udostępnia punkty końcowe do rejestracji użytkownika, logowania, wylogowywania i dostępu do profilu aktualnie zalogowanego użytkownika.

2. Nazwa pakietu/modułu
Kod jest napisany w Pythonie i wykorzystuje framework Flask. W kodzie nie są zdefiniowane konkretne nazwy pakietów lub modułów.

3. Nazwa klasy/pliku
- Plik: app.py
  - Klasy: User, AuthService, AppController

4. Dokumentacja szczegółowa

Klasa: User
- Opis: Reprezentuje użytkownika z nazwą użytkownika i zahashowanym hasłem.
- Metody:
  1. verify_password(password: str) -> bool
    - Opis: Sprawdza, czy podane hasło pasuje do zahashowanego hasła przechowywanego w obiekcie User.
    - Parametry: password (str) - hasło do zweryfikowania.
    - Wartości zwracane: Boolean wskazujący, czy hasło jest poprawne.
    - Ważna logika: Wykorzystuje werkzeug.security.check_password_hash do bezpiecznego porównania zahashowanego i podanego hasła.

Klasa: AuthService
- Opis: Obsługuje rejestrację użytkowników, uwierzytelnianie i zarządzanie sesją.
- Metody:
  1. register(username: str, password: str) -> bool
    - Opis: Rejestruje nowego użytkownika, jeśli nazwa użytkownika już nie istnieje.
    - Parametry: username (str), password (str) - poświadczenia nowego użytkownika.
    - Wartości zwracane: Boolean wskazujący, czy rejestracja zakończyła się sukcesem.
    - Ważna logika: Sprawdza, czy nazwa użytkownika jest już zarejestrowana i haszuje hasło przed zapisaniem go.
  2. authenticate(username: str, password: str) -> bool
    - Opis: Uwierzytelnia użytkownika, sprawdzając podane poświadczenia.
    - Parametry: username (str), password (str) - poświadczenia do uwierzytelnienia.
    - Wartości zwracane: Boolean wskazujący, czy uwierzytelnienie zakończyło się sukcesem.
    - Ważna logika: Wykorzystuje User.verify_password do bezpiecznego porównania zahashowanego i podanego hasła.
  3. get_user(username: str) -> User
    - Opis: Pobiera obiekt użytkownika z pseudo-bazy danych.
    - Parametry: username (str) - nazwa użytkownika do pobrania.
    - Wartości zwracane: Obiekt User lub None, jeśli użytkownik nie istnieje.

Klasa: AppController
- Opis: Implementuje logikę kontrolera aplikacji przy użyciu AuthService.
- Metody:
  1. register_user(username, password) -> bool
    - Opis: Rejestruje nowego użytkownika przez AuthService.
    - Parametry: username (str), password (str) - poświadczenia nowego użytkownika.
    - Wartości zwracane: Boolean wskazujący, czy rejestracja zakończyła się sukcesem.
  2. login_user(username, password) -> bool
    - Opis: Loguje użytkownika przez AuthService i ustawia sesję.
    - Parametry: username (str), password (str) - poświadczenia do uwierzytelnienia.
    - Wartości zwracane: Boolean wskazujący, czy uwierzytelnienie zakończyło się sukcesem.
  3. current_user() -> str
    - Opis: Pobiera nazwę użytkownika aktualnie zalogowanego użytkownika z sesji.
    - Parametry: Brak
    - Wartości zwracane: Nazwa użytkownika aktualnie zalogowanego użytkownika lub None, jeśli nie jest zalogowany.

5. Pseudokod
```
// Klasa: AppController

// Metoda: register_user(username, password)
  1. Wywołaj auth_service.register(username, password)
  2. Jeśli rejestracja zakończy się sukcesem, zwróć odpowiedź JSON z komunikatem "Konto utworzone" i kodem stanu 201
  3. W przeciwnym razie zwróć odpowiedź JSON z komunikatem "Użytkownik już istnieje" i kodem stanu 400

// Metoda: login_user(username, password)
  1. Wywołaj auth_service.authenticate(username, password)
  2. Jeśli uwierzytelnienie zakończy się sukcesem, ustaw session["username"] na podaną nazwę użytkownika i zwróć odpowiedź JSON z komunikatem "Zalogowano pomyślnie"
  3. W przeciwnym razie zwróć odpowiedź JSON z komunikatem "Błędne dane logowania" i kodem stanu 401

// Metoda: current_user()
  1. Pobierz wartość session.get("username")
  2. Jeśli nie znaleziono nazwy użytkownika w sesji, zwróć None
  3. W przeciwnym razie zwróć nazwę użytkownika jako string

// Aplikacja Flask
  1. Utwórz instancję aplikacji Flask
  2. Ustaw klucz tajny dla aplikacji
  3. Zainicjuj instancje auth_service i controller
  4. Zdefiniuj trasy dla rejestracji, logowania, wylogowywania i dostępu do profilu
     - Dla każdej trasy obsłuż przychodzące żądania i zwróć odpowiednie odpowiedzi JSON na podstawie logiki zdefiniowanej w metodach AppController
  5. Uruchom aplikację Flask w trybie debugowania, jeśli skrypt jest wykonywany bezpośrednio
```