import codecs
from configparser import SafeConfigParser

ini = SafeConfigParser()
path = 'hope/report/content_text.ini'
ini.readfp(codecs.open(path, 'r', 'utf8'))
