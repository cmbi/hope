#!/usr/bin/env bash
export HOPE_SETTINGS='../dev_settings.py'
gunicorn --log-level debug --log-file "-" -k gevent -b 0.0.0.0:5000 hope.application:app
