import streamlit as st

def present():
    slides=[('01 / Objective','TubeLab','Parametric 3D tubular modelling • Geometric Modelling II • University of Debrecen','Construct editable hollow tubes from control balls. Compare a perpendicular circular sweep with a sampled sphere envelope; inspect the resulting geometry and export an OBJ mesh.'),('02 / Mathematical foundation','Ball Bézier curves','Four control balls define a cubic centerline and radius function.','Bernstein weights are nonnegative and sum to one. The endpoints interpolate the first and last control balls; interior balls influence the shape without necessarily being touched.'),('03 / Construction','From curve to surface','Sample → transport frames → construct rings → connect triangles','Parallel transport rotates the previous normal by the minimal rotation between successive tangents. The envelope shifts the ring along the tangent when radius varies. Inner and outer rings are joined by annular end faces.'),('04 / Implementation','A numerical modelling laboratory','Python · NumPy · Plotly · Streamlit','The geometry module computes derivatives, frames and indexed meshes. The visualization module displays control balls, rings and frames. Analysis reports length, curvature, surface area and signed-volume magnitude; OBJ export preserves vertices and faces.'),('05 / Evaluation','Results and limitations','Live demonstration: Straight → Spatial S → Taper','A straight cylinder provides an analytic area and volume benchmark. The mesh converges with increased sampling. Local regularity checks are not a global self-intersection proof. AI generated the implementation and documentation; student review and defense are separate.')]
    i=st.session_state.get('slide',0); tag,title,sub,body=slides[i]
    st.caption(tag); st.title(title); st.subheader(sub); st.write(body)
    if i==1:
        st.latex(r'b_i(t)=\binom{3}{i}t^i(1-t)^{3-i}'); st.latex(r'C(t)=\sum b_i(t)P_i,\quad R(t)=\sum b_i(t)r_i')
    if i==2:
        st.latex(r'U=N\cos\theta+B\sin\theta'); st.latex(r'S=C+RU'); st.latex(r'E=C+R(-qT+\sqrt{1-q^2}U),\quad q=R\prime/\|C\prime\|')
    if i==4:
        st.write('Background reading: Farin, Curves and Surfaces for CAGD (5th ed., 2002); Bishop, There Is More than One Way to Frame a Curve (1975).')
    a,b,c=st.columns([1,3,1]);
    if a.button('Previous',disabled=i==0): st.session_state.slide=i-1; st.rerun()
    b.progress((i+1)/5)
    if c.button('Next',disabled=i==4): st.session_state.slide=i+1; st.rerun()
