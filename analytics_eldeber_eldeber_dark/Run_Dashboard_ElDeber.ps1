# Run_Dashboard_ElDeber.ps1
# Abre el dashboard en una nueva ventana de PowerShell y deja esta libre

$projectPath = "D:\Proyecto_Cuadro_Analitico\analytics_eldeber_eldeber_dark"
$port = 8501

# Nueva ventana con venv activado y Streamlit corriendo
Start-Process PowerShell -ArgumentList @(
    "-NoExit",
    "-Command",
    "Set-Location 'D:\Proyecto_Cuadro_Analitico\analytics_eldeber_eldeber_dark'; . .\.venv\Scripts\Activate.ps1; streamlit run src/app.py --server.port $port"
)
