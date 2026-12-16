from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import CultivoForm
from .models import Cultivo

def inicio(request):
    return render(request, "cultivos/inicio.html")

@login_required
def lista(request):
    cultivos = Cultivo.objects.filter(propietario=request.user)
    return render(request, "cultivos/lista.html", {"cultivos": cultivos})

@login_required
def detalle(request, pk):
    cultivo = get_object_or_404(Cultivo, pk=pk, propietario=request.user)
    return render(request, "cultivos/detalle.html", {"cultivo": cultivo})

@login_required
def crear(request):
    if request.method == "POST":
        form = CultivoForm(request.POST)
        if form.is_valid():
            cultivo = form.save(commit=False)
            cultivo.propietario = request.user
            cultivo.save()
            return redirect("cultivos:lista")
    else:
        form = CultivoForm()
    return render(request, "cultivos/formulario.html", {"form": form})
