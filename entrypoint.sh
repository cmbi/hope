#!/bin/sh


service postfix start && \
service rsyslog start && \
exec "$@"
