# Flask Blog

A local Flask and SQLite blog with login, owner-only post editing, and search. Built from the [official Flask tutorial](https://flask.palletsprojects.com/en/stable/tutorial/) and extended with search.

## Run locally

Windows PowerShell:

~~~powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements-dev.txt
py -m flask --app flaskBlog init-db
py -m flask --app flaskBlog run
~~~

Open http://127.0.0.1:5000. Run init-db only for a fresh database; it deletes existing blog data. On Linux or macOS, use `python3` to create the environment and `$source .venv/bin/activate` to activate it.

## Test

~~~bash
python -m pytest -q
~~~

