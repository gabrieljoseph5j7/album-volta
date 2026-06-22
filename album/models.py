from django.db import models


class Curso(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre del curso")
    anio = models.PositiveIntegerField(verbose_name="Año lectivo")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        ordering = ["-anio", "nombre"]

    def __str__(self):
        return f"{self.nombre} - {self.anio}"


class Estudiante(models.Model):
    cedula = models.CharField(max_length=20, primary_key=True, verbose_name="Cédula")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    fecha_nacimiento = models.DateField(verbose_name="Fecha de nacimiento")
    foto = models.ImageField(upload_to="fotos/", blank=True, null=True, verbose_name="Foto")
    curso = models.ForeignKey(
        Curso, on_delete=models.CASCADE, related_name="estudiantes", verbose_name="Curso"
    )

    class Meta:
        verbose_name = "Estudiante"
        verbose_name_plural = "Estudiantes"
        ordering = ["apellido", "nombre"]

    def __str__(self):
        return f"{self.apellido}, {self.nombre} - {self.cedula}"


class Ficha(models.Model):
    estudiante = models.OneToOneField(
        Estudiante, on_delete=models.CASCADE, related_name="ficha", verbose_name="Estudiante"
    )
    direccion = models.CharField(max_length=255, verbose_name="Dirección")
    telefono_contacto = models.CharField(max_length=20, verbose_name="Teléfono de contacto")
    nombre_padre = models.CharField(max_length=200, blank=True, null=True, verbose_name="Nombre del padre")
    nombre_madre = models.CharField(max_length=200, blank=True, null=True, verbose_name="Nombre de la madre")
    ingreso_familiar = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True, verbose_name="Ingreso familiar mensual"
    )
    tipo_vivienda = models.CharField(
        max_length=50,
        choices=[
            ("propia", "Propia"),
            ("alquilada", "Alquilada"),
            ("prestada", "Prestada"),
            ("otro", "Otro"),
        ],
        blank=True,
        null=True,
        verbose_name="Tipo de vivienda",
    )
    numero_hermanos = models.PositiveIntegerField(blank=True, null=True, verbose_name="Número de hermanos")
    seguro_medico = models.BooleanField(default=False, verbose_name="Tiene seguro médico")
    observaciones = models.TextField(blank=True, null=True, verbose_name="Observaciones")

    class Meta:
        verbose_name = "Ficha socioeconómica"
        verbose_name_plural = "Fichas socioeconómicas"

    def __str__(self):
        return f"Ficha de {self.estudiante}"
