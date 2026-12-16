from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Cultivo

class CultivoTests(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(username="alumna", password="ClaveSegura123!")
        self.otro = User.objects.create_user(username="otro", password="ClaveSegura123!")
        self.cultivo = Cultivo.objects.create(
            nombre="Tomate",
            especie="Tomate riñón",
            fecha_siembra="2026-12-01",
            propietario=self.usuario,
        )

    def test_inicio_responde(self):
        response = self.client.get(reverse("cultivos:inicio"))
        self.assertEqual(response.status_code, 200)

    def test_lista_requiere_login(self):
        response = self.client.get(reverse("cultivos:lista"))
        self.assertEqual(response.status_code, 302)

    def test_usuario_ve_sus_cultivos(self):
        self.client.login(username="alumna", password="ClaveSegura123!")
        response = self.client.get(reverse("cultivos:lista"))
        self.assertContains(response, "Tomate")

    def test_usuario_no_ve_cultivo_ajeno(self):
        self.client.login(username="otro", password="ClaveSegura123!")
        response = self.client.get(reverse("cultivos:lista"))
        self.assertNotContains(response, "Tomate")

    def test_detalle_ajeno_devuelve_404(self):
        self.client.login(username="otro", password="ClaveSegura123!")
        response = self.client.get(reverse("cultivos:detalle", args=[self.cultivo.pk]))
        self.assertEqual(response.status_code, 404)

    def test_crear_cultivo_asigna_propietario(self):
        self.client.login(username="alumna", password="ClaveSegura123!")
        response = self.client.post(reverse("cultivos:crear"), {
            "nombre": "Lechuga",
            "especie": "Romana",
            "fecha_siembra": "2026-12-10",
            "notas": "Primera prueba",
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Cultivo.objects.filter(nombre="Lechuga", propietario=self.usuario).exists())
