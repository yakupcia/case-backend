from rest_framework import serializers
from django.core.exceptions import ObjectDoesNotExist
from users.models import Post, User
from .comment_serializer import CommentSerializer


class PostSerializer(serializers.ModelSerializer):
    userId = serializers.IntegerField(required=True, write_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'userId', 'title', 'body', 'comments']
    
    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['userId'] = instance.user.id
        return representation
    
    def validate_userId(self, value):
        try:
            user = User.objects.get(id=value)
            return value
        except User.DoesNotExist:
            raise serializers.ValidationError(f'User with id {value} does not exist.')
        except ValueError:
            raise serializers.ValidationError('Invalid user ID format.')
    
    def create(self, validated_data):
        user_id = validated_data.pop('userId')
        user = User.objects.get(id=user_id)
        validated_data['user'] = user
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        user_id = validated_data.pop('userId', None)
        if user_id:
            user = User.objects.get(id=user_id)
            validated_data['user'] = user
        return super().update(instance, validated_data)

