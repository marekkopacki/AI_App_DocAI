![Capgemini Logo](https://www.capgemini.com/wp-content/themes/capgemini2020/assets/images/logo.svg)

### Make it real.

---


### Capgemini Logo

![Capgemini Logo](https://www.capgemini.com/wp-content/themes/capgemini2020/assets/images/logo.svg)

### Uczyń to rzeczywistością.

---

1. Przegląd
Dostarczony kod to skrypt testowy dla aplikacji Flask obsługującej rejestrację i logowanie użytkowników z wykorzystaniem JWT (JSON Web Tokens). Wykorzystuje SQLAlchemy do operacji bazodanowych oraz Flask-JWT-Extended do obsługi tokenów JWT. Skrypt testuje punkty końcowe rejestracji i logowania, aby upewnić się, że działają poprawnie.

2. Nazwa pakietu/modułu
Kod jest napisany jako samodzielny skrypt Python (test_app.py) i nie należy do konkretnego pakietu lub modułu.

3. Nazwa klasy/pliku
- Plik: test_app.py
  - Funkcje: setup_module, test_register_and_login

4. Dokumentacja szczegółowa

Funkcja: setup_module(module)
- Opis: Inicjalizuje bazę danych przez usunięcie wszystkich tabel i utworzenie ich ponownie.
- Parametry: module (obiekt) - moduł testowy, który jest konfigurowany.
- Wartości zwracane: Brak
- Ważna logika: Wykorzystuje metody drop_all i create_all SQLAlchemy do zarządzania bazą danych.

Funkcja: test_register_and_login()
- Opis: Testuje punkty końcowe rejestracji i logowania przez wysyłanie żądań POST z prawidłowymi danymi uwierzytelniającymi oraz sprawdzanie odpowiedzi.
- Parametry: Brak (odbiera dane z JSON w treści żądania).
- Wartości zwracane: Brak
- Ważna logika:
  - Wysyła żądanie POST do punktu końcowego '/register' z następującym ładunkiem JSON:
    - username: 'test'
    - password: '123'
    - Sprawdza, czy kod stanu odpowiedzi to 201 (Utworzono).
  - Wysyła żądanie POST do punktu końcowego '/login' z tymi samymi danymi:
    - username: 'test'
    - password: '123'
    - Sprawdza, czy kod stanu odpowiedzi to 200 (OK) oraz czy token jest zwracany w JSON.

5. Pseudokod
```
// Funkcja: setup_module(module)
  1. Usuń wszystkie istniejące tabele bazy danych za pomocą metody drop_all SQLAlchemy.
  2. Utwórz ponownie wszystkie niezbędne tabele bazy danych za pomocą metody create_all SQLAlchemy.

// Funkcja: test_register_and_login()
  1. Zainicjuj klienta testowego Flask.
  2. Wyślij żądanie POST do punktu końcowego '/register' z następującym ładunkiem JSON:
     - username: 'test'
     - password: '123'
  3. Sprawdź, czy kod stanu odpowiedzi to 201 (Utworzono).
  4. Wyślij żądanie POST do punktu końcowego '/login' z tymi samymi danymi:
     - username: 'test'
     - password: '123'
  5. Sprawdź, czy kod stanu odpowiedzi to 200 (OK) oraz czy token jest zwracany w JSON.
```