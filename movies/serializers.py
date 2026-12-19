from django.db.models import Avg
from rest_framework import serializers
from movies.models import Movie
#from genres.models import Genre
#from actors.models import Actor

#Serializer Serializer
'''
class MovieSerializer(serializers.Serializer):
    title = serializers.CharField()
    genre = serializers.PrimaryKeyRelatedField(
        queryset = Genre.objects.all(),
    )
    release_date = serializers.DateField()
    actors = serializers.PrimaryKeyRelatedField(
        queryset = Actor.objects.all(),
        many = True,
    )
    resume = serializers.CharField()
'''


#Model Serializer
class MovieModelSerializer(serializers.ModelSerializer):

    rate = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Movie
        fields = '__all__'
    
    
    #Calculo manual de rate
    '''def get_rate(self, obj):
        reviews = obj.reviews.all()

        if reviews:
            sum_reviews = 0

            for review in reviews:
                sum_reviews += review.stars

                reviews_count = reviews.count()

                return round(sum_reviews / reviews_count, 1)
                
            print(sum_reviews)

        return None
    '''

    #Utilizando funções (Avg) do ORM do Django
    def get_rate(self, obj):
        rate = obj.reviews.aggregate(Avg('stars'))['stars__avg']

        if rate:
            return round(rate, 1)
        return None


    def validate_release_date(self, value):
        if value.year <1900:
            raise serializers.ValidationError("A data de lançamento não poder ser anterior à 1990")
        return value


    def validate_resume(self, value):
        if len(value) >350:
            raise serializers.ValidationError("Você digitou mais de 15 caracteres, o máximo permitido neste campo")
        return value
    