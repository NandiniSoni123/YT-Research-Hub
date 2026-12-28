from rest_framework import serializers
from .models import Search


class SearchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Search
        fields = ["id", "keyword", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_keyword(self, value):
        keyword = value.strip()

        if not keyword:
            raise serializers.ValidationError("Keyword cannot be empty.")

        return keyword
