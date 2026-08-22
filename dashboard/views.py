from django.http import HttpResponse

def home_view(request):
    return HttpResponse("""
        <main style="font-family: system-ui, sans-serif; padding: 2rem; max-width: 600px; margin: 0 auto;">
            <h1 style="color: #1e293b;">DevLife Hub</h1>
            <p style="color: #475569;">Sistema de control de estudio y bitácora técnica inicializado con éxito.</p>
            <span style="background: #e2e8f0; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.875rem;">
                Estado: Online (TI3V41)
            </span>
        </main>
    """)