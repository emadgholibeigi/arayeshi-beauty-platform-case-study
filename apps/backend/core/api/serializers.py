from rest_framework import serializers


class LiveHealthSerializer(serializers.Serializer):  # type: ignore[misc]
    status = serializers.ChoiceField(choices=["ok"])
    service = serializers.CharField()
    check = serializers.ChoiceField(choices=["live"])


class ReadyHealthSerializer(serializers.Serializer):  # type: ignore[misc]
    status = serializers.ChoiceField(choices=["ok", "error"])
    dependencies = serializers.DictField(child=serializers.CharField())
