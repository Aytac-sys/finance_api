# Finance API

A small REST API for saving income and expense records. It uses FastAPI and SQLite (aiosqlite), without ORM.

## Setup and run

```
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/docs

## Token

Send the header `X-Token: secret-token-123` with every request.
You can change it with the `API_TOKEN` environment variable.

## Endpoints

- POST /records - add a record
- GET /records - list all records
- GET /records/{id} - get one record
- DELETE /records/{id} - delete a record

## Questions

**1. Middleware or dependency for the token? One advantage?**
I used a dependency. I added it to the router, so all four endpoints check the token and I don't repeat the code. The advantage is that /docs still opens without a token, because the check is only on the /records router.

**2. Why are parameterized queries safer than f-strings?**
With `?` the value is sent separately from the SQL, so the database treats it only as data. With an f-string the input becomes part of the command. For example, if a DELETE used an f-string and the input was `1 OR 1=1`, all records would be deleted.

**3. Difference between RecordCreate and RecordResponse?**
RecordCreate is what the client sends, so it has no id. RecordResponse is what the API returns, and it has the id that the database created. They are separate because the client should not choose the id.

**4. What happens on POST /records?**
The request first goes into the logging middleware in `main.py`. The router in `routers/records.py` matches it, `auth.py` checks the token and `schemas.py` validates the body. Then `database.py` inserts the row into SQLite, the router returns it with the new id and status 201, and the middleware prints the log line.

**5. The hardest bug and how I fixed it**
The tricky part is the status code for a missing token. If auth.py uses Header(), the header becomes required and FastAPI returns 422 before the token check runs. Using Header(default=None) lets the check run, so the API returns 401 as the brief asks.
