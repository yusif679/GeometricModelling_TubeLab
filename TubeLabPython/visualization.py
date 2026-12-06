import numpy as np
import plotly.graph_objects as go

def scene(m,balls,wire=False,rings=False,controls=True,spine=True,frame=False,solid=True):
    fig=go.Figure(); v=m['V']; f=m['F']
    if solid: fig.add_trace(go.Mesh3d(x=v[:,0],y=v[:,1],z=v[:,2],i=f[:,0],j=f[:,1],k=f[:,2],color='#38bdf8',opacity=.86,lighting=dict(ambient=.45,diffuse=.8,specular=.5),name='Hollow mesh'))
    def line(p,name,color,width=3,legend=False):
        fig.add_trace(go.Scatter3d(x=p[:,0],y=p[:,1],z=p[:,2],mode='lines',line=dict(color=color,width=width),name=name,showlegend=legend))
    if spine: line(m['C'],'Centerline','#fbbf24',6,True)
    if controls:
        line(balls[:,:3],'Control polygon','#a78bfa',3,True)
        fig.add_trace(go.Scatter3d(x=balls[:,0],y=balls[:,1],z=balls[:,2],mode='markers+text',text=['P'+str(i) for i in range(len(balls))],marker=dict(size=7,color='#a78bfa'),name='Control centers'))
        u,w=np.meshgrid(np.linspace(0,2*np.pi,20),np.linspace(0,np.pi,12))
        for x,y,z,r in balls:
            fig.add_trace(go.Surface(x=x+r*np.cos(u)*np.sin(w),y=y+r*np.sin(u)*np.sin(w),z=z+r*np.cos(w),opacity=.16,showscale=False,colorscale=[[0,'#a78bfa'],[1,'#a78bfa']],showlegend=False,hoverinfo='skip'))
    if rings or wire:
        for ring in m['outer'][::1 if wire else max(1,len(m['C'])//12)]: line(np.vstack([ring,ring[0]]),'Ring','#94a3b8',1 if wire else 3)
    if wire:
        for j in range(m['outer'].shape[1]): line(m['outer'][:,j],'Longitudinal','#64748b',1)
    if frame:
        for i in range(0,len(m['C']),max(1,len(m['C'])//8)):
            for key,col in [('T','#f87171'),('N','#4ade80'),('B','#60a5fa')]: line(np.array([m['C'][i],m['C'][i]+m[key][i]*.7]),key,col,5)
    fig.update_layout(template='plotly_dark',height=620,margin=dict(l=0,r=0,t=0,b=0),scene=dict(aspectmode='data'),uirevision='tube',legend=dict(orientation='h'))
    return fig
