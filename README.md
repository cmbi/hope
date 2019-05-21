HOPE is an easy-to-use web service that analyses the structural effects of a
point mutation in a protein sequence. HOPE is available online at
[https://www3.cmbi.umcn.nl/hope/](https://www3.cmbi.umcn.nl/hope/).

# Installation

The following sections describe how to setup development and production
environments using docker.

## Dependencies

There are only two dependencies because docker is used for development,
testing, and deployment.

* docker >= 1.12.3
* docker-compose >= 1.8.1

Follow the instructions on the docker website to install docker for your
system. docker-compose can be installed system-wide using pip.

## Services that HOPE depends on

The following services, you need to set up yourself locally for HOPE to work. Then set their URL in "hope/settings.py".

* Hommod: https://github.com/cmbi/hommod
* Kmad Web: https://github.com/cmbi/kmad-web
* reprof restful service: https://github.com/cmbi/reprof-api
* yascript restful service: https://github.com/cmbi/yascript

## Development

Fork [the repository](https://github.com/cmbi/hope-flask) to your own account
and then clone the fork:

    git clone git@github.com:<youraccount>/hope-flask

Add the upstream repository:

    cd hope-flask
    git remote add upstream git@github.com:cmbi/hope-flask

In the project folder, build the docker images:

    docker-compose build --force-rm

To start the development environment, run:

    ./run_dev.sh

During development the various containers are configured to restart the
contained application if code changes are detected. This removes the need to
restart containers after every change; however, because celery is used and some
tasks can take a long time to finish, restarting in the middle of a job may
cause undesired side-effects.

## Deployment

Currently deployment is manual and follows a similar process as the development
environment.

Log in to the production machine and clone the upstream project:

    git clone git@github.com:cmbi/hope-flask


In the project folder, build the docker images:

    docker-compose build --force-rm

To run the container in production:

    docker-compose up -d
