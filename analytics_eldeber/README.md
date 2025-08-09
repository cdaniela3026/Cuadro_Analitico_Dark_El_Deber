# Cuadro Analítico - El Deber

Dashboard de analítica digital conectable a las APIs oficiales de TikTok, Facebook, Instagram, X (Twitter) y YouTube.

## Requisitos
- Python 3.10+
- (Opcional) Virtualenv

## Instalación rápida
```bash
cd analytics_eldeber
python -m venv .venv
# Windows PowerShell
. .venv/Scripts/Activate.ps1
# Linux/Mac
# source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env  # crea tus tokens
streamlit run src/app.py
```

## Variables de entorno
Ver `.env.example`. Reemplaza con tus tokens oficiales.

## Estructura
```
analytics_eldeber/
  src/
    app.py
    pages/
      1_Overview.py
      2_Facebook.py
      3_Instagram.py
      4_TikTok.py
      5_X.py
      6_YouTube.py
      7_WebMetrics.py
    services/
      api_clients.py
    utils/
      charts.py
      formatting.py
  data/
    sample/
      sample_posts.csv
      sample_web_metrics.csv
  .streamlit/
    config.toml
  .env.example
  requirements.txt
  README.md
```

## Roadmap (Fase 1)
- 🔌 Conectores básicos (endpoints más usados) por cada red.
- 📊 Tarjetas de métricas (posts, views, likes, engagement).
- 📈 Evolución por fechas (líneas/áreas).
- 🗂️ Filtros por medio, red y rango de fecha.
- ⬇️ Exportar imagen/PDF de vistas (MVP).

## Notas
- Este repo incluye datos `sample` para arrancar sin APIs.
- Para producción, mueve los secretos a un gestor (p. ej. Streamlit Secrets, Vault).

