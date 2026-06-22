from rest_framework import serializers
from .models import Curso, Estudiante, Ficha


class FichaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ficha
        fields = "__all__"


class FichaNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ficha
        exclude = ["id", "estudiante"]


class EstudianteSerializer(serializers.ModelSerializer):
    ficha = FichaSerializer(read_only=True)

    class Meta:
        model = Estudiante
        fields = "__all__"


class EstudianteCreateSerializer(serializers.ModelSerializer):
    ficha = FichaNestedSerializer()

    class Meta:
        model = Estudiante
        fields = "__all__"

    def create(self, validated_data):
        ficha_data = validated_data.pop("ficha")
        estudiante = Estudiante.objects.create(**validated_data)
        Ficha.objects.create(estudiante=estudiante, **ficha_data)
        return estudiante

    def update(self, instance, validated_data):
        ficha_data = validated_data.pop("ficha", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if ficha_data:
            ficha = instance.ficha
            for attr, value in ficha_data.items():
                setattr(ficha, attr, value)
            ficha.save()
        return instance


class CursoSerializer(serializers.ModelSerializer):
    estudiantes = EstudianteSerializer(many=True, read_only=True)

    class Meta:
        model = Curso
        fields = "__all__"
