

class ImageInfo:
    def __init__(self):
        self.stills = {}
        self.movies = {}
        self.blast_result = None
        self.structure_result = None
        self.stills_result = None
        self.movies_result = None

    def has_missing_images(self):
        return len(self.stills) <= 0 or len(self.movies) <= 0 or \
               False in self.stills.values() or False in self.movies.values()

    def get_text(self):
        text = ""

        text += "stills: {}\n".format(len(self.stills))
        for still in self.stills:
            if self.stills[still]:
                text += "{}: present\n".format(still)
            else:
                text += "{}: absent\n".format(still)

        text += "movies: {}\n".format(len(self.movies))
        for movie in self.movies:
            if self.movies[movie]:
                text += "{}: present\n".format(still)
            else:
                text += "{}: absent\n".format(still)

        text += "blast result: {}\n".format(self.blast_result)

        text += "structure result: {}\n".format(self.structure_result)

        text += "stills result: {}\n".format(self.stills_result)

        text += "movies result: {}\n".format(self.movies_result)

        return text
