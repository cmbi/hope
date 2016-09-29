import codecs
from ConfigParser import SafeConfigParser

ini = SafeConfigParser()
path = 'hope/report/content_text.ini'
ini.readfp(codecs.open(path, 'r', 'utf8'))
