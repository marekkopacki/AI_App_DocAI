![Capgemini Logo](https://www.capgemini.com/wp-content/themes/capgemini2020/assets/images/logo.svg)

### Make it real.

---


### Capgemini Logo

![Capgemini Logo](https://www.capgemini.com/wp-content/themes/capgemini2020/assets/images/logo.svg)

### Uczyń to rzeczywistością.

---

1. Przegląd
Dostarczony kod to aplikacja Flask implementująca funkcjonalność uwierzytelniania użytkowników z wykorzystaniem JWT (JSON Web Tokens). Wykorzystuje SQLAlchemy do operacji bazodanowych i Flask-JWT-Extended do obsługi tokenów JWT. Aplikacja posiada punkty końcowe do rejestracji użytkownika, logowania, dostępu do profilu użytkownika oraz punkt końcowy zarezerwowany dla administratorów.

2. Nazwa pakietu/modułu
Kod jest napisany jako samodzielny skrypt Python (app_jwt.py) i nie należy do konkretnego pakietu lub modułu.

3. Nazwa klasy/pliku
- Plik: app_jwt.py
  - Klasy: User (model SQLAlchemy dla tabeli użytkowników), Logger (niejawnie zdefiniowany, ale używany do logowania)

4. Dokumentacja szczegółowa

Klasa: User
- Opis: Reprezentuje użytkownika z nazwą użytkownika, zahashowanym hasłem i rolą.
- Metody:
  1. verify_password(password: str) -> bool
    - Opis: Sprawdza, czy podane hasło pasuje do zahashowanego hasła przechowywanego w obiekcie User.
    - Parametry: password (str) - hasło do zweryfikowania.
    - Wartości zwracane: Boolean wskazujący, czy hasło jest poprawne.
    - Ważna logika: Wykorzystuje werkzeug.security.check_password_hash do bezpiecznego porównania zahashowanego i podanego hasła.

Funkcja/metoda: register()
- Opis: Obsługuje rejestrację użytkownika przez tworzenie nowego obiektu User w bazie danych.
- Parametry: Brak (odbiera dane z żądania JSON w nagłówku).
- Wartości zwracane: Odpowiedź JSON z komunikatem i kodem stanu.
- Ważna logika:
  - Sprawdza, czy nazwa użytkownika już istnieje.
  - Haszuje podane hasło przed zapisaniem go w bazie danych.
  - Loguje informacje o rejestracji użytkownika.

Funkcja/metoda: login()
- Opis: Uwierzytelnia użytkownika przez sprawdzenie podanych poświadczeń i zwraca token dostępu JWT.
- Parametry: Brak (odbiera dane z żądania JSON w nagłówku).
- Wartości zwracane: Odpowiedź JSON z tokenem lub komunikatem o błędzie i kodem stanu.
- Ważna logika:
  - Zapytuje bazę danych o użytkownika z podaną nazwą użytkownika.
  - Weryfikuje podane hasło za pomocą User.verify_password.
  - Generuje token dostępu JWT, jeśli uwierzytelnienie się powiedzie.
  - Loguje informacje o logowaniu użytkownika.

Funkcja/metoda: profile()
- Opis: Zwraca informacje profilowe zalogowanego użytkownika po zweryfikowaniu tokena bearer JWT.
- Parametry: Brak
- Wartości zwracane: Odpowiedź JSON z tożsamością użytkownika lub komunikatem o błędzie i kodem stanu.
- Ważna logika:
  - Wykorzystuje dekorator jwt_required z Flask-JWT-Extended do weryfikacji tokena bearer JWT.
  - Pobiera tożsamość aktualnego użytkownika za pomocą get_jwt_identity.

Funkcja/metoda: admin()
- Opis: Zwraca powitalny komunikat dla administratorów po zweryfikowaniu tokena bearer JWT i sprawdzeniu roli użytkownika.
- Parametry: Brak
- Wartości zwracane: Odpowiedź JSON z komunikatem lub komunikatem o błędzie i kodem stanu.
- Ważna logika:
  - Wykorzystuje dekorator jwt_required z Flask-JWT-Extended do weryfikacji tokena bearer JWT.
  - Sprawdza, czy rola aktualnego użytkownika to 'admin'.
    - Jeśli nie, zwraca odpowiedź JSON z komunikatem "Zabronione" i kodem stanu 403.
  - Zwraca odpowiedź JSON z komunikatem "Witaj administratorze".

5. Pseudokod
```
// Klasa: User

// Metoda: verify_password(password)
  1. Porównaj zahashowane hasło w obiekcie User z podanym hasłem za pomocą werkzeug.security.check_password_hash.
  2. Zwróć Boolean wskazujący, czy hasło jest poprawne.

// Funkcja/metoda: register()
  1. Odbierz dane z żądania JSON w nagłówku.
  2. Sprawdź, czy nazwa użytkownika już istnieje w bazie danych.
     - Jeśli tak, zwróć odpowiedź JSON z komunikatem "Użytkownik istnieje" i kodem stanu 400.
  3. Utwórz nowy obiekt User z podaną nazwą użytkownika, zahashowanym hasłem i rolą.
  4. Dodaj nowego użytkownika do sesji i zapisz zmiany w bazie danych.
  5. Zaloguj informacje o rejestracji użytkownika.
  6. Zwróć odpowiedź JSON z komunikatem "Zarejestrowano" i kodem stanu 201.

// Funkcja/metoda: login()
  1. Odbierz dane z żądania JSON w nagłówku.
  2. Zapytuj bazę danych o użytkownika z podaną nazwą użytkownika.
     - Jeśli użytkownik nie istnieje, zwróć odpowiedź JSON z komunikatem "Nieprawidłowe poświadczenia" i kodem stanu 401.
  3. Zweryfikuj podane hasło za pomocą User.verify_password.
     - Jeśli hasło jest niepoprawne, zwróć odpowiedź JSON z komunikatem "Nieprawidłowe poświadczenia" i kodem stanu 401.
  4. Wygeneruj token dostępu JWT z nazwą użytkownika i rolą.
  5. Zaloguj informacje o logowaniu użytkownika.
  6. Zwróć odpowiedź JSON z wygenerowanym tokenem.

// Funkcja/metoda: profile()
  1. Zweryfikuj token bearer JWT za pomocą dekoratora jwt_required z Flask-JWT-Extended.
  2. Pobierz tożsamość aktualnego użytkownika z claimu JWT.
  3. Zwróć odpowiedź JSON z tożsamością użytkownika.

// Funkcja/metoda: admin()
  1. Zweryfikuj token bearer JWT za pomocą dekoratora jwt_required z Flask-JWT-Extended.
  2. Sprawdź, czy rola aktualnego użytkownika to 'admin'.
     - Jeśli nie, zwróć odpowiedź JSON z komunikatem "Zabronione" i kodem stanu 403.
  3. Zwróć odpowiedź JSON z komunikatem "Witaj administratorze".
```