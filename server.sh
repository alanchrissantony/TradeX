#!/usr/bin/env bash

set -e

HOST=${HOST}
PORT=${PORT}

exec python manage.py runserver "$HOST:$PORT"
