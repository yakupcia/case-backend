from rest_framework import serializers
from django.core.exceptions import ObjectDoesNotExist
from users.models import Comment, Post


class CommentSerializer(serializers.ModelSerializer):
    postId = serializers.IntegerField(required=True, write_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'postId', 'name', 'email', 'body']
    
    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['postId'] = instance.post.id
        return representation
    
    def validate_postId(self, value):
        try:
            post = Post.objects.get(id=value)
            return value
        except Post.DoesNotExist:
            raise serializers.ValidationError(f'Post with id {value} does not exist.')
        except ValueError:
            raise serializers.ValidationError('Invalid post ID format.')
    
    def create(self, validated_data):
        post_id = validated_data.pop('postId')
        post = Post.objects.get(id=post_id)
        validated_data['post'] = post
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        post_id = validated_data.pop('postId', None)
        if post_id:
            post = Post.objects.get(id=post_id)
            validated_data['post'] = post
        return super().update(instance, validated_data)

