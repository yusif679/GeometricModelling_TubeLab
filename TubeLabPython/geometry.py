"""Ball Bézier sampling, rotation-minimizing frames and indexed hollow meshes."""
import numpy as np
from math import comb

def basis(t,n):
    return np.column_stack([comb(n,i)*t**i*(1-t)**(n-i) for i in range(n+1)])

def sample(balls, count):
    t=np.linspace(0,1,count); n=len(balls)-1
    values=basis(t,n)@balls
    d=basis(t,n-1)@(n*np.diff(balls,axis=0))
    dd=basis(t,n-2)@(n*(n-1)*np.diff(balls,n=2,axis=0))
    speed=np.linalg.norm(d[:,:3],axis=1)
    if np.min(speed)<1e-8: raise ValueError('Centerline has a stationary sample; adjust control points.')
    T=d[:,:3]/speed[:,None]
    curvature=np.linalg.norm(np.cross(d[:,:3],dd[:,:3]),axis=1)/speed**3
    return t,values,T,curvature,d[:,3]/speed

def frames(T):
    # Minimal rotation between consecutive tangent vectors (Rodrigues formula).
    axis=np.eye(3)[np.argmin(np.abs(T[0]))]; normal=np.cross(T[0],axis); normal/=np.linalg.norm(normal)
    normals=[normal]
    for a,b in zip(T[:-1],T[1:]):
        v=np.cross(a,b); c=np.clip(a@b,-1,1)
        if c < -0.999999: raise ValueError('Tangent reversal: increase resolution or adjust curve.')
        normal=normal+np.cross(v,normal)+np.cross(v,np.cross(v,normal))/(1+c)
        normal-=b*(normal@b); normal/=np.linalg.norm(normal); normals.append(normal)
    N=np.array(normals); return N,np.cross(T,N)

def build(balls,count=60,sides=32,wall=.15,method='Sweep'):
    t,q,T,k,slope=sample(np.asarray(balls,float),count); C=q[:,:3]; R=q[:,3]
    if wall<=0 or wall>=min(R): raise ValueError('Wall must be positive and smaller than every sampled radius.')
    N,B=frames(T); theta=np.arange(sides)*2*np.pi/sides
    U=N[:,None,:]*np.cos(theta)[None,:,None]+B[:,None,:]*np.sin(theta)[None,:,None]
    if method=='Sphere envelope':
        if np.max(np.abs(slope))>=1: raise ValueError('Envelope requires |radius derivative| < centerline speed.')
        # Sphere envelope satisfies (X-C)·C′ = -R R′.
        U=U*np.sqrt(1-slope**2)[:,None,None]-T[:,None,:]*slope[:,None,None]
    outer=C[:,None,:]+R[:,None,None]*U; inner=C[:,None,:]+(R-wall)[:,None,None]*U
    V=np.concatenate([outer.reshape(-1,3),inner.reshape(-1,3)]); F=[]; offset=count*sides
    def quad(a,b,c,d): F.extend([(a,b,c),(a,c,d)])
    for i in range(count-1):
        for j in range(sides):
            a=i*sides+j; b=i*sides+(j+1)%sides; c=b+sides; d=a+sides
            quad(a,b,c,d); quad(a+offset,d+offset,c+offset,b+offset)
    for j in range(sides):
        a=j;b=(j+1)%sides;quad(b,a,a+offset,b+offset)
        a+=(count-1)*sides;b+=(count-1)*sides;quad(a,b,b+offset,a+offset)
    F=np.array(F); A,D,E=V[F[:,0]],V[F[:,1]],V[F[:,2]]
    area=np.linalg.norm(np.cross(D-A,E-A),axis=1).sum()/2
    volume=abs(np.einsum('ij,ij->i',A,np.cross(D,E)).sum()/6)
    return dict(t=t,C=C,R=R,T=T,N=N,B=B,k=k,slope=slope,outer=outer,inner=inner,V=V,F=F,area=area,volume=volume,length=np.linalg.norm(np.diff(C,axis=0),axis=1).sum())

def obj(mesh):
    return '\n'.join(['# TubeLab']+['v %.8f %.8f %.8f'%tuple(v) for v in mesh['V']]+['f %d %d %d'%tuple(f+1) for f in mesh['F']])
