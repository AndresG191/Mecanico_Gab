from django.shortcuts import render, get_object_or_404, redirect
from .models import Auto, Servicio
from .forms import AutoForm, ServicioForm
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from django.http import HttpResponse
from reportlab.platypus import HRFlowable
from reportlab.lib.styles import ParagraphStyle


# Create your views here.
def inicio(request):
    total_autos = Auto.objects.count()
    total_servicios = Servicio.objects.count()
    servicios_recientes = Servicio.objects.select_related('auto').order_by('-fecha')[:5]
    return render(request, 'taller/inicio.html', {
        'total_autos': total_autos,
        'total_servicios': total_servicios,
        'servicios_recientes': servicios_recientes,
    })

def lista_autos(request):
    autos = Auto.objects.all().order_by('propietario')
    return render(request, 'taller/autos_lista.html', {'autos': autos})

def registrar_auto(request):
    if request.method == 'POST':
        form = AutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_autos')
    else:
        form = AutoForm()
    return render(request, 'taller/auto_form.html', {'form': form})

def detalle_auto(request, pk):
    auto = get_object_or_404(Auto, pk=pk)
    servicios = auto.servicios.all().order_by('-fecha')
    return render(request, 'taller/auto_detalle.html', {'auto': auto, 'servicios': servicios})

def registrar_servicio(request, pk):
    auto = get_object_or_404(Auto, pk=pk)
    if request.method == 'POST':
        form = ServicioForm(request.POST)
        if form.is_valid():
            servicio = form.save(commit=False)
            servicio.auto = auto
            servicio.save()
            return redirect('detalle_auto', pk=auto.pk)
    else:
        form = ServicioForm()
    return render(request, 'taller/servicio_form.html', {'form': form, 'auto': auto})

def buscar(request):
    query = request.GET.get('q', '')
    autos = Auto.objects.filter(propietario__icontains=query) | Auto.objects.filter(marca__icontains=query) | Auto.objects.filter(modelo__icontains=query) | Auto.objects.filter(telefono__icontains=query) | Auto.objects.filter(placa__icontains=query)
    return render(request, 'taller/buscar.html', {'autos': autos, 'query': query})

def editar_auto(request, pk):
    auto = get_object_or_404(Auto, pk=pk)
    if request.method == 'POST':
        form = AutoForm(request.POST, instance=auto)
        if form.is_valid():
            form.save()
            return redirect('detalle_auto', pk=auto.pk)
    else:
        form = AutoForm(instance=auto)
    return render(request, 'taller/auto_form.html', {'form': form, 'auto': auto})

def eliminar_auto(request, pk):
    auto = get_object_or_404(Auto, pk=pk)
    if request.method == 'POST':
        auto.delete()
        return redirect('lista_autos')
    return render(request, 'taller/eliminar_auto.html', {'auto': auto})

def eliminar_servicio(request, pk):
    servicio = get_object_or_404(Servicio, pk=pk)
    auto_pk = servicio.auto.pk
    if request.method == 'POST':
        servicio.delete()
        return redirect('detalle_auto', pk=auto_pk)
    return render(request, 'taller/eliminar_servicio.html', {'servicio': servicio})

def cambiar_estado_servicio(request, pk):
    servicio = get_object_or_404(Servicio, pk=pk)
    auto_pk  = servicio.auto.pk
    if request.method == 'POST':
        nuevo_estado = request.POST.get('estado')
        print(f"Estado recibido: {nuevo_estado}")
        print(f"Estados válidos: {dict(Servicio.ESTADOS)}")
        if nuevo_estado in dict(Servicio.ESTADOS):
            servicio.estado = nuevo_estado
            servicio.save()
            print(f"Estado guardado: {servicio.estado}")
    return redirect('detalle_auto', pk=auto_pk)

def editar_servicio(request, pk):
    servicio = get_object_or_404(Servicio, pk=pk)
    auto_pk = servicio.auto.pk
    if request.method == 'POST':
        form = ServicioForm(request.POST, instance=servicio)
        if form.is_valid():
            form.save()
            return redirect('detalle_auto', pk=auto_pk)
    else:
        form = ServicioForm(instance=servicio)
    return render(request, 'taller/editar_servicio.html', {'form': form, 'servicio': servicio})

def generar_pdf(request, pk):
    auto     = get_object_or_404(Auto, pk=pk)
    ids      = request.GET.getlist('servicios')
    servicios = auto.servicios.filter(pk__in=ids)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="servicio_{auto.placa}.pdf"'

    doc    = SimpleDocTemplate(response, pagesize=letter)
    styles = getSampleStyleSheet()
    story  = []


    estilo_empresa = ParagraphStyle('empresa', fontSize=20, fontName='Helvetica-Bold')
    story.append(Paragraph("Servicio Vazquez", estilo_empresa))
    story.append(Spacer(1,20))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.black))
    story.append(Spacer(1, 12))
    # Título
    story.append(Paragraph(f"Reporte de Servicio", styles['Title']))
    story.append(Spacer(1, 12))

    # Datos del propietario
    story.append(Paragraph("Datos del Propietario", styles['Heading2']))
    datos_propietario = [
        ['Nombre:', auto.propietario],
        ['Teléfono:', auto.telefono],
    ]
    t = Table(datos_propietario, colWidths=[120, 350])
    t.setStyle(TableStyle([
        ('FONTNAME',  (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTSIZE',  (0,0), (-1,-1), 11),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(Spacer(1, 12))

    # Datos del vehículo
    story.append(Paragraph("Datos del Vehículo", styles['Heading2']))
    datos_auto = [
        ['Marca y Modelo:', f"{auto.marca} {auto.modelo}"],
        ['Placa:', auto.placa],
        ['Año:', str(auto.año)],
        ['Color:', auto.color],
    ]
    t2 = Table(datos_auto, colWidths=[120, 350])
    t2.setStyle(TableStyle([
        ('FONTNAME',  (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTSIZE',  (0,0), (-1,-1), 11),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t2)
    story.append(Spacer(1, 12))

    # Historial de servicios seleccionados
    story.append(Paragraph("Servicios Seleccionados", styles['Heading2']))
    encabezado = [['Fecha', 'Descripción', 'Kilometraje', 'Costo', 'Estado']]
    estilo_celda = ParagraphStyle('celda', fontsize=10, wordWrap='CJK')

    filas = encabezado + [
        [
            Paragraph(str(s.fecha), estilo_celda),
            Paragraph(s.descripcion, estilo_celda),
            Paragraph(f"{s.kilometraje} km", estilo_celda),
            Paragraph(f"${s.costo}", estilo_celda),
            Paragraph(s.get_estado_display(), estilo_celda),
        ]
        for s in servicios
    ]
    t3 = Table(filas, colWidths=[80, 180, 80, 70, 80])
    t3.setStyle(TableStyle([
        ('BACKGROUND',   (0,0), (-1,0), colors.black),
        ('TEXTCOLOR',    (0,0), (-1,0), colors.white),
        ('FONTNAME',     (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE',     (0,0), (-1,-1), 10),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.lightgrey]),
        ('GRID',         (0,0), (-1,-1), 0.5, colors.grey),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('VALIGN',       (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(t3)

    doc.build(story)
    return response

