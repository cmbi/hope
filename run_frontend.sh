#!/bin/sh

docker-compose -f docker-compose.yml -f docker-compose-dev.yml run --rm -p "5000:5000" web python $1
