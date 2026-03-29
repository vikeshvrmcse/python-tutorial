# api/models.py

from mongoengine import Document, StringField, DateField

class Book(Document):
    title = StringField(required=True, max_length=100)
    author = StringField(required=True, max_length=100)
    published_date = DateField()
