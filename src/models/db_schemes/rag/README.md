## Run Alembic Migrations

### Configuration

```bash
cp alembic.ini.example alembic.ini
```

- update the `alembic.ini` with your database credentials (`sqlalchemy.url`)

### (Opetinal) Create a new migration

```bash
alembic revision --autogegerate - "Add..."
```

### Upgrade the database

```bash
alembic upgrade head
```
