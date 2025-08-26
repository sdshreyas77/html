from mongoengine import Document, StringField, EmailField
 
class User(Document):
    name = StringField(required=True)
    phone = StringField(required=True, unique=True)
    email = EmailField(required=True, unique=True)
    gender = StringField(choices=["M", "F", "O"])
    blood_group = StringField()
 
    meta = {
        'collection': 'details'
    }