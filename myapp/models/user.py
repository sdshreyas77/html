from datetime import datetime
from mongoengine import Document, StringField, DateTimeField


class User(Document):
    name = StringField(required=True, max_length=120)
    email = StringField(required=True, unique=True)
    phone_number = StringField(required=True)
    created_at = DateTimeField(default=datetime.utcnow)
    updated_at = DateTimeField(default=datetime.utcnow)

    meta = {
        "collection": "users",
        "indexes": ["email"],
        "ordering": ["-created_at"],
    }

    def save(self, *args, **kwargs):
        self.updated_at = datetime.utcnow()
        return super().save(*args, **kwargs)


