#!/usr/bin/env bash

/usr/bin/env bash run_celery.sh &> /dev/null &
behave tests/features
