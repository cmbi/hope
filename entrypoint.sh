#!/bin/sh


service postfix start && exec "$@"
