import os

def cleanup_report_files (report):

    paths = []
    if 'movies' in report:
        paths.extend (report ['movies'])
    if 'stills' in report:
        paths.extend (report ['stills'])

    parents = []
    for path in paths:
        if not os.path.isfile (path):
            continue

        parent = os.path.dirname (path)
        if parent not in parents:
            parents.append (parent)

        os.remove (path)

    for parent in parents:
        if len (os.listdir (parent)) <= 0:
            os.rmdir (parent)
