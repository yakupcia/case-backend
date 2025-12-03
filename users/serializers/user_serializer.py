from rest_framework import serializers
from django.db import transaction
from django.core.exceptions import ValidationError as DjangoValidationError
from users.models import User
from .post_serializer import PostSerializer
from .album_serializer import AlbumSerializer
from .todo_serializer import TodoSerializer


class AddressSerializer(serializers.Serializer):
    street = serializers.CharField(required=False, allow_blank=True)
    suite = serializers.CharField(required=False, allow_blank=True)
    city = serializers.CharField(required=False, allow_blank=True)
    zipcode = serializers.CharField(required=False, allow_blank=True)
    geo = serializers.DictField(required=False, allow_null=True)


class CompanySerializer(serializers.Serializer):
    name = serializers.CharField(required=False, allow_blank=True)


class UserSerializer(serializers.ModelSerializer):
    posts = PostSerializer(many=True, read_only=True)
    albums = AlbumSerializer(many=True, read_only=True)
    todos = TodoSerializer(many=True, read_only=True)
    
    # Nested objects - read/write
    address = AddressSerializer(required=False, allow_null=True)
    company = CompanySerializer(required=False, allow_null=True)

    class Meta:
        model = User
        fields = [
            'id', 'name', 'username', 'email', 'address', 
            'phone', 'website', 'company', 'posts', 'albums', 'todos'
        ]
    
    @transaction.atomic
    def create(self, validated_data):
        # extract nested objects
        address_data = validated_data.pop('address', None)
        company_data = validated_data.pop('company', None)
        
        try:
            # create 
            user = User.objects.create(**validated_data)
            
            if address_data:
                user.address_street = address_data.get('street', '')
                user.address_suite = address_data.get('suite', '')
                user.address_city = address_data.get('city', '')
                user.address_zipcode = address_data.get('zipcode', '')
                
                geo = address_data.get('geo')
                if geo:
                    user.address_geo_lat = geo.get('lat', '')
                    user.address_geo_lng = geo.get('lng', '')
                user.save()
            
            if company_data:
                user.company_name = company_data.get('name', '')
                user.save()
            
            return user
        except DjangoValidationError as e:
            raise serializers.ValidationError(e.message_dict if hasattr(e, 'message_dict') else str(e))
        except Exception as e:
            raise serializers.ValidationError({
                'non_field_errors': [f'An error occurred while creating user: {str(e)}']
            })
    
    @transaction.atomic
    def update(self, instance, validated_data):
        # extract nested objects
        address_data = validated_data.pop('address', None)
        company_data = validated_data.pop('company', None)
        
        try:
            # update
            for attr, value in validated_data.items():
                setattr(instance, attr, value)
            
            # update address
            if address_data is not None:
                instance.address_street = address_data.get('street', '')
                instance.address_suite = address_data.get('suite', '')
                instance.address_city = address_data.get('city', '')
                instance.address_zipcode = address_data.get('zipcode', '')
                
                geo = address_data.get('geo')
                if geo:
                    instance.address_geo_lat = geo.get('lat', '')
                    instance.address_geo_lng = geo.get('lng', '')
            
            if company_data is not None:
                instance.company_name = company_data.get('name', '')
            
            instance.save()
            return instance
        except DjangoValidationError as e:
            raise serializers.ValidationError(e.message_dict if hasattr(e, 'message_dict') else str(e))
        except Exception as e:
            raise serializers.ValidationError({
                'non_field_errors': [f'An error occurred while updating user: {str(e)}']
            })
    
    def to_representation(self, instance):
        """Custom representation to return nested objects"""
        representation = super().to_representation(instance)
        
        if any([instance.address_street, instance.address_suite, instance.address_city, 
                instance.address_zipcode, instance.address_geo_lat, instance.address_geo_lng]):
            address = {
                'street': instance.address_street or '',
                'suite': instance.address_suite or '',
                'city': instance.address_city or '',
                'zipcode': instance.address_zipcode or '',
            }
            
            if instance.address_geo_lat or instance.address_geo_lng:
                address['geo'] = {
                    'lat': instance.address_geo_lat or '',
                    'lng': instance.address_geo_lng or ''
                }
            
            representation['address'] = address
        else:
            representation['address'] = None
        
        if instance.company_name:
            representation['company'] = {
                'name': instance.company_name
            }
        else:
            representation['company'] = None
        
        return representation

