from django.shortcuts import render
from rest_framework import viewsets, parsers
from .models import Curso, Estudiante, Ficha
from .serializers import CursoSerializer, EstudianteSerializer, EstudianteCreateSerializer


def home(request):
    cursos = Curso.objects.all().prefetch_related("estudiantes").order_by("nombre")
    estudiantes = Estudiante.objects.all().select_related("curso", "ficha").order_by("nombre", "apellido")
    fichas_count = Ficha.objects.count()
    return render(request, "album/home.html", {
        "cursos": cursos,
        "estudiantes": estudiantes,
        "fichas_count": fichas_count,
    })


class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all().order_by("nombre")
    serializer_class = CursoSerializer


class EstudianteViewSet(viewsets.ModelViewSet):
    queryset = Estudiante.objects.all().order_by("nombre", "apellido")
    parser_classes = [parsers.MultiPartParser, parsers.FormParser, parsers.JSONParser]

    def get_serializer_class(self):
        if self.action in ("create", "update", "partial_update"):
            return EstudianteCreateSerializer
        return EstudianteSerializer
