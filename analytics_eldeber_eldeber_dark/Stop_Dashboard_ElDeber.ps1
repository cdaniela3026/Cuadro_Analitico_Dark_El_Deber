# Stop_Dashboard_ElDeber.ps1
# Mata cualquier proceso que use el puerto 8501 (Streamlit por defecto en este proyecto)

$port = 8501
$connections = netstat -ano | Select-String -Pattern (":$port\s")

if ($connections) {
    $pids = ($connections -replace '.*\s+(\d+)$','$1') | Select-Object -Unique
    foreach ($pid in $pids) {
        try {
            taskkill /PID $pid /F | Out-Null
            Write-Host "Detenido proceso PID $pid en puerto $port"
        } catch {
            Write-Warning "No se pudo detener PID $pid: $_"
        }
    }
} else {
    Write-Host "No se encontraron procesos usando el puerto $port."
}
