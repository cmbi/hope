import json


class ImageInfo:
    def __init__(self):
        self.stills = {}
        self.movies = {}
        self.structure = None
        self.model = None

    def __repr__(self):
        return "stills: {}, movies: {}, structure: {}, model: {}".format(self.stills, self.movies, self.structure, self.model)

    def has_missing_images(self):
        has_no_images = len(self.stills) <= 0 or len(self.movies) <= 0 or \
                        False in self.stills.values() or False in self.movies.values()

        has_structure = self.structure is not None or self.model is not None and not 'error' in self.model

        return has_structure and has_no_images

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

        text += "structure: {}\n".format(json.dumps(self.structure))

        text += "model: {}\n".format(json.dumps(self.model))

        return text
