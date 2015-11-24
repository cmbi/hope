#!/usr/bin/env bash
export HOPE_SETTINGS='../dev_settings.py'
celery -A hope.application:celery worker -B -n hope.%n
