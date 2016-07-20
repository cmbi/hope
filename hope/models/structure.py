from mongoengine import *


class Structure(object):
    ac_code = StringField(required=True)
    ac_code_template = StringField()

    def is_model(self):
        return self.ac_code_template is not None
