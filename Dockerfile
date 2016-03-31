FROM python:2.7-onbuild
RUN rm /bin/sh && ln -s /bin/bash /bin/sh

EXPOSE 5000
ENV HOPE_SETTINGS /usr/src/app/dev_settings.py

RUN apt-get install -y curl
RUN useradd -m hope -G root
RUN chmod g+rwx -R /usr/src/app
RUN su hope -c "curl https://raw.githubusercontent.com/creationix/nvm/v0.31.0/install.sh | bash"

WORKDIR /usr/src/app
RUN su hope -c "source ~/.nvm/nvm.sh; nvm install v4.4.0; npm install -g bower; bower install"
#RUN nvm install v4.4.0
#WORKDIR /usr/src/app
#RUN npm install -g bower

CMD su hope -c "gunicorn -k gevent -b 0.0.0.0:5000 hope.application:app"

#CMD ["gunicorn", "-k", "gevent", "-b", "0.0.0.0:5000", "hope.application:app"]
