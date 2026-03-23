from rest_framework import serializers

class RecommendRequestSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
    n = serializers.IntegerField(default=10)