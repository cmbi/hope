node {
  stage('Checkout') {
    checkout scm
  }

  stage('Build') {
    sh 'docker-compose build --force-rm'
  }

  stage('Test') {
    sh 'docker-compose -f docker-compose.yml -f docker-compose-dev.yml run --no-deps --rm web nosetests --with-xunit --cover-xml --cover-erase --with-coverage --cover-inclusive --cover-package hope tests/unit'
    junit 'nosetests.xml'
  }
}
