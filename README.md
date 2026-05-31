# Online Course API

## Autor

Imię i nazwisko: [UZUPEŁNIJ]

Numer albumu: [UZUPEŁNIJ]

## Spis treści

- Cel projektu
- Technologie
- Wymagania
- Instalacja
- Zmienne środowiskowe
- Endpointy
- Widoki API
- JWT
- Struktura projektu
- ERD
- Zabezpieczenia
- Problemy techniczne
- Licencja

## Cel projektu

REST API do zarządzania kursami online z wykorzystaniem Django REST Framework i uwierzytelniania JWT.

## Technologie

- Python 3
- Django 5
- Django REST Framework
- Simple JWT
- Cryptography
- SQLite3

## Wymagania

- Python 3.x
- Django 5.x
- DRF
- SQLite3

## Instalacja

bash python -m venv .venv source .venv/bin/activate  pip install -r requirements.txt  python manage.py migrate  python manage.py createsuperuser  python manage.py runserver 

## Zmienne środowiskowe

env SECRET_KEY= DEBUG= ALLOWED_HOSTS= ACCESS_TOKEN_LIFETIME= REFRESH_TOKEN_LIFETIME= 

## Endpointy

| Endpoint | Metoda |
|-----------|----------|
| /api/register/ | POST |
| /api/login/ | POST |
| /api/refresh/ | POST |
| /api/courses/ | GET |
| /api/courses/create/ | POST |
| /api/courses/<uuid>/ | GET |
| /api/courses/<uuid>/update/ | PUT/PATCH |
| /api/courses/<uuid>/delete/ | DELETE |
| /api/lessons/ | GET |
| /api/lessons/create/ | POST |
| /api/profiles/ | GET |
| /api/enrollments/ | GET/POST/PUT/PATCH/DELETE |

## Widoki API

- RegisterView
- CourseListView
- CourseDetailView
- CourseCreateView
- CourseUpdateView
- CourseDeleteView
- LessonListView
- LessonDetailView
- LessonCreateView
- LessonUpdateView
- LessonDeleteView
- StudentProfileListView
- StudentProfileDetailView
- StudentProfileUpdateView
- StudentProfileDeleteView
- enrollment_view

## JWT

Projekt wykorzystuje JWT podpisywane algorytmem ES512 z użyciem kluczy asymetrycznych PEM.

## Struktura projektu

- api/
- config/
- keys/
- manage.py
- requirements.txt
- README.md

## ERD

Diagram wygenerowany automatycznie na podstawie modeli.

## Zabezpieczenia

- JWT ES512
- Uwierzytelnianie użytkowników
- Autoryzacja właściciela zasobu
- Walidacja danych
- Zmienne środowiskowe
- Wykluczenie kluczy PEM z repozytorium

## Problemy techniczne

- Konfiguracja ES512
- Generowanie kluczy PEM
- Generowanie diagramu ERD

## Licencja

MIT