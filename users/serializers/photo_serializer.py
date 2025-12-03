from rest_framework import serializers
from django.core.exceptions import ObjectDoesNotExist
from users.models import Photo, Album


class PhotoSerializer(serializers.ModelSerializer):
    albumId = serializers.IntegerField(required=True, write_only=True)
    thumbnailUrl = serializers.CharField(source='thumbnail_url', required=False)

    class Meta:
        model = Photo
        fields = ['id', 'albumId', 'title', 'url', 'thumbnailUrl']
    
    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['albumId'] = instance.album.id
        representation['thumbnailUrl'] = instance.thumbnail_url
        return representation
    
    def validate_albumId(self, value):
        try:
            album = Album.objects.get(id=value)
            return value
        except Album.DoesNotExist:
            raise serializers.ValidationError(f'Album with id {value} does not exist.')
        except ValueError:
            raise serializers.ValidationError('Invalid album ID format.')
    
    def create(self, validated_data):
        album_id = validated_data.pop('albumId')
        album = Album.objects.get(id=album_id)
        validated_data['album'] = album
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        album_id = validated_data.pop('albumId', None)
        if album_id:
            album = Album.objects.get(id=album_id)
            validated_data['album'] = album
        return super().update(instance, validated_data)

