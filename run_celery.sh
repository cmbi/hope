#!/usr/bin/env bash
export HOPE_SETTINGS='../dev_settings.py'
celery -A hope.application:celery beat &
celery -A hope.application:celery worker -Ofair -Q hope_blast -n hope_blast.%n &
celery -A hope.application:celery worker -Ofair -Q hope_features -n hope_features.%n &
celery -A hope.application:celery worker -Ofair -Q hope_media -n hope_media.%n &
