from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "description", "status", "priority", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_title(self, value: str) -> str:
        if not value or not value.strip():
            raise serializers.ValidationError("Название не может быть пустым.")
        return value.strip()

    def validate_description(self, value: str) -> str:
        cleaned = value.strip() if value else ""
        if len(cleaned) < 10:
            raise serializers.ValidationError(
                "Описание должно содержать минимум 10 символов."
            )
        return cleaned

    def validate_priority(self, value: int) -> int:
        if not (1 <= value <= 5):
            raise serializers.ValidationError(
                "Приоритет должен быть от 1 до 5."
            )
        return value