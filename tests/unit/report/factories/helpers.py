import codecs
from ConfigParser import SafeConfigParser

# TODO: Hardcoded path
ini = SafeConfigParser()
path = '/home/jon/projects/jonblack/hope-flask/hope/report/content_text.ini'
ini.readfp(codecs.open(path, 'r', 'utf8'))
