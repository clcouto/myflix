from rest_framework import serializers
from actors.models import Actor


#Model Serializer
class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = '__all__'
        

    