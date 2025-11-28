from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import GatepassRequest
from .forms import GatepassForm

@login_required
def request_gatepass(request):
    if request.method == "POST":
        form = GatepassForm(request.POST)
        if form.is_valid():
            gatepass = form.save(commit=False)
            gatepass.requester = request.user
            gatepass.save()
            return redirect('gatepass_list')
    else:
        form = GatepassForm()
    return render(request, 'gatepass/request_gatepass.html', {'form': form})

@login_required
def gatepass_list(request):
    gatepasses = GatepassRequest.objects.filter(requester=request.user)
    return render(request, 'gatepass/gatepass_list.html', {'gatepasses': gatepasses})
@login_required
def approve_gatepass(request, pk):
    gatepass = get_object_or_404(GatepassRequest, pk=pk)
    gatepass.status = "APPROVED"
    gatepass.approved_by = request.user
    gatepass.save()
    return redirect('gatepass_list')
def homepage(request):
    return render(request, 'gatepass/homepage.html')
@login_required
def dashboard(request):
    gatepasses = GatepassRequest.objects.filter(requester=request.user)
    return render(request, 'gatepass/dashboard.html', {'gatepasses': gatepasses})
@login_required
def dashboard(request):
    return render(request, 'gatepass/dashboard.html')
