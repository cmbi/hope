# Deployment

## Pre-requisites

* sudo apt-get install redis-server
* sudo apt-get install mongodb-server
* npm
* bower

## Installation

* sudo useradd -d /srv/www/hope hope
* sudo passwd hope
* sudo su hope
* git clone https://github.com/cmbi/hope-flask.git
* (switch to correct branch if required)
* source /usr/local/bin/virtualenvwrapper.sh
* mkvirtualenv --no-site-packages hope
* pip install -r requirements
* wget https://bitbucket.org/jurko/suds/get/94664ddd46a6.zip
* unzip 94664ddd46a6.zip
* cd jurko-suds-94664ddd46a6
* python setup.py install
* bower install
* sudo cp nginx.conf /etc/nginx/sites-available (adjust ports)
* sudo cp supervisor.conf /etc/supervisor/conf.d/hope.conf (adjust ports)
* sudo cp dev_settings.py /etc/hope.cfg (adjust settings for production)
* sudo service nginx restart
* sudo service supervisor restart
* sudo supervisorctl status (check everything is working)
* sudo mkdir /var/local/hope
* sudo chown hope:hope /var/local/hope
