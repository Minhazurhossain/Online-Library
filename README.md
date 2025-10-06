# Online Library (Django + Tailwind CDN)

Features:
- User registration, login/logout
- Browse books with search and category filter
- Book details with cover, description, average rating
- Registered users can write reviews (rating optional)
- Admin/staff users can add books

## Quickstart

```bash
python -m venv venv && source venv/bin/activate  # on Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  # make an admin (to add books)
python manage.py runserver
```

Visit http://127.0.0.1:8000/ — log in or register. If you logged in as staff, you can add books via **Add Book** or via `/admin/`.
