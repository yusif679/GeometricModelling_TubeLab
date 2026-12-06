import streamlit as st
import numpy as np
import pandas as pd
from geometry import build,basis,obj
from presets import PRESETS
from visualization import scene
from presentation import present
st.set_page_config(page_title='TubeLab',page_icon='◉',layout='wide')
st.sidebar.title('◉ TubeLab'); page=st.sidebar.radio('Workspace',['Home','3D Modeller','Curve Laboratory','Geometric Analysis','Presentation'])
if page=='Home':
    st.title('TubeLab | Parametric tubular modelling'); st.subheader('Ball Bézier curves • Rotation-minimizing frames • Hollow meshes')
    st.write('An interactive numerical geometry laboratory. Choose 3D Modeller or Presentation in the sidebar.'); b=np.array(PRESETS['Spatial S']); st.plotly_chart(scene(build(b),b,controls=False),use_container_width=True); st.stop()
if page=='Presentation': present(); st.stop()
preset=st.sidebar.selectbox('Geometry preset',list(PRESETS)); st.sidebar.caption('Edit the four control balls below. Units are arbitrary.')
with st.expander('Control balls: center coordinates and radius',expanded=page=='3D Modeller'):
    df=st.data_editor(pd.DataFrame(PRESETS[preset],columns=['X','Y','Z','Radius']),key='balls_'+preset,hide_index=True,use_container_width=True,column_config={'Radius':st.column_config.NumberColumn(min_value=.05,max_value=5.)})
balls=df.to_numpy(float); method=st.sidebar.radio('Construction',['Sweep','Sphere envelope']); count=st.sidebar.slider('Spine samples',12,120,60); sides=st.sidebar.slider('Radial segments',8,64,32); wall=st.sidebar.slider('Wall thickness',.02,.5,.15,.01)
try: m=build(balls,count,sides,wall,method)
except ValueError as e: st.error(str(e)); st.stop()
if np.max(m['k']*m['R'])>=1: st.warning('High curvature relative to radius: possible local folding. Global intersections are not tested.')
if page=='3D Modeller':
    st.title('3D Modeller'); a,b,c,d,e,f=st.columns(6); solid=a.checkbox('Surface',True); wire=b.checkbox('Wireframe'); rings=c.checkbox('Rings'); controls=d.checkbox('Control balls',True); spine=e.checkbox('Centerline',True); frame=f.checkbox('Frames'); st.plotly_chart(scene(m,balls,wire,rings,controls,spine,frame,solid),use_container_width=True); st.download_button('Export OBJ',obj(m),'tubelab.obj'); st.caption(f"{len(m['V']):,} vertices · {len(m['F']):,} triangles")
elif page=='Curve Laboratory':
    st.title('Curve Laboratory'); st.latex(r'C(t)=\sum b_i(t)P_i,\quad R(t)=\sum b_i(t)r_i'); st.subheader('Bernstein basis'); st.line_chart(pd.DataFrame(basis(m['t'],3),index=m['t'],columns=['b0','b1','b2','b3'])); st.subheader('Centerline coordinates'); st.line_chart(pd.DataFrame(m['C'],index=m['t'],columns=['X','Y','Z'])); st.subheader('Radius function'); st.line_chart(pd.DataFrame({'Outer':m['R'],'Inner':m['R']-wall},index=m['t']))
else:
    st.title('Geometric Analysis'); cols=st.columns(4)
    for col,label,key in zip(cols,['Length','Surface area','Material volume','Max curvature'],['length','area','volume','k']): col.metric(label,f"{np.max(m[key]):.3f}")
    st.subheader('Curvature along the centerline'); st.line_chart(pd.DataFrame({'Curvature':m['k']},index=m['t'])); st.subheader('Radius change per unit arc length'); st.line_chart(pd.DataFrame({'dR/ds':m['slope']},index=m['t'])); st.caption('Area and volume are mesh estimates; volume is physically meaningful only for non-self-intersecting geometry.')
    st.download_button('Export sampled data',pd.DataFrame({'t':m['t'],'radius':m['R'],'curvature':m['k']}).to_csv(index=False),'samples.csv')
