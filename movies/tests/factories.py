from factory.django import DjangoModelFactory
from factory import Faker
from movies.models import Movies


class MovieFactory(DjangoModelFactory):
    class Meta:
        model = Movies
        
    title = Faker('sentence', nb_words=4)
    genres = Faker('pylist', nb_elements=3, variable_nb_elements=True, value_types=['str'])