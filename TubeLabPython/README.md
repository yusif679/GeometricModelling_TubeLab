# TubeLab — Geometric Modelling II
Python application for cubic Ball Bézier tubular structures. Run `pip install -r requirements.txt` then `streamlit run app.py`. Tests: `python -m unittest -v`.

## Deployment
Upload all files (including .streamlit if possible) to a GitHub repository. At https://share.streamlit.io select Create app, choose the repository and branch, set app.py as entry point and deploy. Python 3.12 is a suitable choice. No local setup is required for visitors.

## Mathematics
Bernstein weights blend four centers and radii. Analytic first and second derivatives provide tangents and curvature. Discrete parallel transport uses minimal rotations to maintain perpendicular frames. Sweep rings are perpendicular to the tangent; sphere envelope rings instead satisfy (X-C)·C′ = -RR′, derived by differentiating |X-C|²-R²=0 at fixed X. The envelope requires |R′|<|C′|. Inner radius is R-w; in envelope mode w is a sphere-radius difference, not guaranteed physical normal thickness. Rings are triangulated and joined at ends. Area is summed triangle area; volume is the magnitude of the signed tetrahedral sum. Self-intersections are not globally checked. Four control balls only; no Hermite interpolation or direct dragging.

## Defense sequence
Open Presentation and advance five slides. In 3D Modeller choose Straight, hide control balls, rotate to see the bore. Choose Spatial S, turn on rings and frames, edit a control coordinate. Choose Taper and switch Sweep / Sphere envelope. Explain why the contact circle shifts when radius changes. Open Curve Laboratory to show basis weights and radius; Analysis to show curvature and mesh estimates. Export OBJ if requested.

## References (background, not claimed reproductions)
G. Farin, Curves and Surfaces for CAGD, fifth edition, 2002. R. L. Bishop, There Is More than One Way to Frame a Curve, American Mathematical Monthly 82 (1975), 246–251. Bibliographic details not independently checked in this session.
