from gzip import GzipFile

from urllib.request import Request, urlopen

from hope.services.types import ServiceError


def get_pdb_contents(pdbid):
    part = pdbid[1:3]
    url = 'http://ftp.wwpdb.org/pub/pdb/data/structures/divided/pdb/%s/pdb%s.ent.gz' % (part, pdbid)

    try:
        request = Request(url)
        request.add_header('Accept-Encoding', 'gzip')
        response = urlopen(request)
        gzipfile = GzipFile(fileobj=response)

        return gzipfile.read().decode('ascii')
    except Exception as e:
        raise ServiceError(str(e))
