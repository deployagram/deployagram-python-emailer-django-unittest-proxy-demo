# Deployagram Python Emailer Demo (Django, unittest)

A minimal Python HTTP service built with Django, and a `unittest` service test suite. The application plays
the part of an **Emailer**: it accepts a request to send an email and logs it. It does not send anything.

## What it does

The application serves one endpoint:

```
POST /Emailer/email
Content-Type: application/json

{
  "email": "random@anemail.com",
  "subject": "Any subject is valid",
  "body": "Plain text body for an email"
}
```

| Situation                | Response                                           |
|--------------------------|----------------------------------------------------|
| Valid request            | `204 No Content`, `Content-Type: application/json` |
| Body is not valid JSON   | `400 Bad Request`                                  |
| Any method except `POST` | `405 Method Not Allowed`                           |

On a valid request it prints a line to the console.

## Tech

* Python 3.13
* Django 5.2 for the server, requests for the tests, and the standard library's `unittest` as the test runner

## Project layout

```
emailer/
    views.py    the POST /Emailer/email view
    email.py    the request body and its parser
emailer_project/
    settings.py  settings (no database, no secrets)
    urls.py      the one route
    wsgi.py      the WSGI application
tests/
    support.py                            serves the Emailer on a free port for each test class
    test_receive_email.py                 service test for a valid request
    test_reject_invalid_email_request.py  service test for the 400 and 405 responses
manage.py
```

## Run the application

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py runserver 8080 --noreload
```

## Run the tests

```bash
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m unittest
```

## License Files

You will need to obtain a license to be able to use Deployagram. This can be done through the deployagram.com site.

## Deployagram

The tests are instrumented with Deployagram. Each test class that inherits from `EmailerTestCase` routes its requests through
the Deployagram HTTP Proxy, which forwards them to the Emailer on port 8080 and records the traffic in the Collector.

To run the tests with Deployagram, copy the `.env` and `.deployagram` files into this folder. Neither is checked in.
Then run `python -m unittest`. The `deployagram-unittest` package finds or starts the Collector and Proxy, and stops the
ones it started.

The `deployagram-unittest` package (and the packages it needs) is pinned in `requirements.txt`, so `pip install -r requirements.txt` installs it from PyPI.