from rest_framework import serializers
from .models import Movies
from django.core.exceptions import ObjectDoesNotExist


class MovieSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Movies
        fields = ['id', 'genres', 'title']
        
from typing import Any

class PreferencesDetailSerializer(serializers.Serializer):
    genre = serializers.CharField(max_length=100,
    allow_blank=True, required=False)
    director = serializers.CharField(max_length=100,
    allow_blank=True, required=False)
    actor = serializers.CharField(max_length=100,
    allow_blank=True, required=False)
    year = serializers.IntegerField(min_value=1900,
    max_value=2099, required=False, allow_null=False)
    def validate(self, data: dict[str, Any]) -> dict[str, Any]:
        # Check if all fields are empty or not provided
        if all(value in [None, ""] for value in data.values()):
            raise serializers.ValidationError(
            "At least one preference must be provided."
            )
        return data
class AddPreferenceSerializer(serializers.Serializer):
    new_preferences = PreferencesDetailSerializer()

class AddToWatchHistorySerializer(serializers.Serializer):
    id = serializers.IntegerField()
    def validate_id(self, value: int) -> int:
        """
        Check if the id corresponds to an existing movie.
        """
        if not Movies.objects.filter(id=value).exists():
            raise serializers.ValidationError("Invalid movie ID. No such movie exists.")
        return value
    
class PreferencesSerializer(serializers.Serializer):
    genre = serializers.ListField(child=serializers.CharField(),required=False)
    director = serializers.ListField(child=serializers.CharField(),
    required=False)
    actor = serializers.ListField(child=serializers.CharField(),
    required=False)
    year = serializers.ListField(child=serializers.CharField(),
    required=False)
