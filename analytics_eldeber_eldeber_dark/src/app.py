import streamlit as st, pandas as pd
import plotly.express as px
import sys
from pathlib import Path
from datetime import date, timedelta
from utils.formatting import inject_css, trend_card
from utils.charts import branded_bar, brand_color, world_choropleth

st.set_page_config(page_title='Cuadro Analítico - El Deber', layout='wide', page_icon='📊')
BASE = Path(__file__).parent.resolve()
sys.path.insert(0, str(BASE))          # para imports desde raíz
sys.path.insert(0, str(BASE / "src"))  # para imports desde src

BASE_DIR=Path(__file__).resolve().parents[1]; DATA_DIR=BASE_DIR/'data'/'sample'; ASSETS_DIR=BASE_DIR/'assets'
left,right=st.columns([1,6]); left.image(str(ASSETS_DIR/'logo_el_deber.png'), width=180); right.markdown("<h1 style='margin-top:0.2rem'>Cuadro Analítico - El Deber</h1>", unsafe_allow_html=True); right.caption('Tema dark + acentos por red.')
st.sidebar.header('Filtros'); quick=st.sidebar.radio('Rango rápido',['7 días','14 días','30 días','Personalizado'], index=2)
today=date.today(); date_to=today; date_from=today - timedelta(days=29)
if quick=='7 días': date_from=today - timedelta(days=6)
elif quick=='14 días': date_from=today - timedelta(days=13)
elif quick=='30 días': date_from=today - timedelta(days=29)
else: date_from=st.sidebar.date_input('Desde', today - timedelta(days=30)); date_to=st.sidebar.date_input('Hasta', today)
all_df=pd.read_csv(DATA_DIR/'sample_posts.csv', parse_dates=['date']); all_platforms=list(all_df['platform'].dropna().unique()); selected_platforms=st.sidebar.multiselect('Redes', options=all_platforms, default=all_platforms)
accent='#16a34a'
if len(selected_platforms)==1: accent=brand_color(selected_platforms[0])
inject_css(accent)
mask_now=(all_df['date'].dt.date>=date_from)&(all_df['date'].dt.date<=date_to)&(all_df['platform'].isin(selected_platforms)); df_now=all_df[mask_now]
days=(date_to-date_from).days+1; prev_to=date_from - pd.Timedelta(days=1); prev_from=prev_to - pd.Timedelta(days=days-1)
mask_prev=(all_df['date'].dt.date>=prev_from)&(all_df['date'].dt.date<=prev_to)&(all_df['platform'].isin(selected_platforms)); df_prev=all_df[mask_prev]
sum_or_0=lambda d,c:int(d[c].sum()) if not d.empty else 0
now_posts,sum_views,now_ints = sum_or_0(df_now,'posts'), sum_or_0(df_now,'views'), sum_or_0(df_now,'interactions'); now_eng=(now_ints/sum_views) if sum_views else 0
prev_posts,prev_views,prev_ints = sum_or_0(df_prev,'posts'), sum_or_0(df_prev,'views'), sum_or_0(df_prev,'interactions'); prev_eng=(prev_ints/prev_views) if prev_views else None
delta=lambda a,b: None if b in (None,0) else (a-b)/b
c1,c2,c3,c4=st.columns(4)
trend_card(c1,'Publicaciones', now_posts, delta(now_posts, prev_posts),'vs período anterior', accent=accent)
trend_card(c2,'Vistas', sum_views, delta(sum_views, prev_views),'vs período anterior', accent=accent)
trend_card(c3,'Interacciones', now_ints, delta(now_ints, prev_ints),'vs período anterior', accent=accent)
trend_card(c4,'Engagement rate', f"{now_eng:.2%}", delta(now_eng, prev_eng) if prev_eng is not None else None,'vs período anterior', accent=accent)
avg_posts_day=(now_posts/max(1,days)); best_platform= df_now.groupby('platform')['views'].sum().sort_values(ascending=False).index[0] if not df_now.empty else '—'; share_eng=f"{(now_ints/max(1,sum_views)):.2%}" if sum_views else '0.00%'
s1,s2,s3,s4=st.columns(4); trend_card(s1,'Prom. posts/día', f"{avg_posts_day:.1f}", accent=accent); trend_card(s2,'Mejor plataforma', best_platform, accent=accent); trend_card(s3,'Tasa interacción', share_eng, accent=accent); trend_card(s4,'Rango fechas', f"{date_from:%d/%m}–{date_to:%d/%m}", accent=accent)
st.markdown('### Tendencia de publicaciones'); ts=df_now.groupby('date',as_index=False)['posts'].sum(); st.plotly_chart(px.line(ts,x='date',y='posts',title='Posts por día',template='plotly_dark'), use_container_width=True)
st.markdown('### Cobertura geográfica y mix de redes'); g1,g2=st.columns([2,1]); geo_path=DATA_DIR/'sample_geo_views.csv'
import pandas as pddf
if geo_path.exists(): geo_df=pddf.read_csv(geo_path)
else: geo_df=pddf.DataFrame({'iso3':['BOL','ARG','BRA','USA','ESP','MEX'],'views':[12000,18000,52000,45000,22000,30000]})
with g1: st.plotly_chart(world_choropleth(geo_df.rename(columns={'views':'value'}), code_col='iso3', value_col='value', title='Focos de calor por vistas'), use_container_width=True)
with g2:
    byp=df_now.groupby('platform', as_index=False)[['views']].sum().sort_values('views', ascending=False)
    pie=px.pie(byp, names='platform', values='views', title='Participación por red', template='plotly_dark', hole=.45, color='platform', color_discrete_map={'Facebook':'#1877F2','Instagram':'#E1306C','TikTok':'#69C9D0','X':'#000000','YouTube':'#FF0000','Web':'#16a34a'})
    pie.update_layout(showlegend=True, margin=dict(l=0,r=0,t=40,b=0)); st.plotly_chart(pie, use_container_width=True)
st.markdown('### Por red (período seleccionado)'); bypf=df_now.groupby('platform',as_index=False)[['posts','views','interactions']].sum(); st.plotly_chart(__import__('utils.charts', fromlist=['']).branded_bar(bypf,'platform','views','platform','Vistas por red'), use_container_width=True); st.dataframe(bypf.sort_values('views', ascending=False), use_container_width=True)
