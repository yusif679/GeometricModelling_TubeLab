import unittest
import numpy as np
from collections import Counter
from geometry import build,basis
from presets import PRESETS
class GeometryTests(unittest.TestCase):
    def test_basis(self): np.testing.assert_allclose(basis(np.linspace(0,1,50),3).sum(axis=1),1)
    def test_cylinder(self):
        m=build(PRESETS['Straight'],60,128,.2); self.assertAlmostEqual(m['length'],6); self.assertAlmostEqual(m['volume'],np.pi*(1-.8**2)*6,delta=.01); self.assertAlmostEqual(m['area'],2*np.pi*6*1.8+2*np.pi*(1-.8**2),delta=.03)
    def test_topology(self):
        for p in PRESETS.values():
            m=build(p); edges=Counter(tuple(sorted((a,b))) for f in m['F'] for a,b in zip(f,np.roll(f,-1))); self.assertTrue(all(v==2 for v in edges.values())); np.testing.assert_allclose(np.sum(m['T']*m['N'],axis=1),0,atol=1e-10)
    def test_envelope(self):
        m=build(PRESETS['Taper'],method='Sphere envelope'); u=m['outer']-m['C'][:,None,:]; np.testing.assert_allclose(np.linalg.norm(u,axis=2),np.broadcast_to(m['R'][:,None],u.shape[:2])); np.testing.assert_allclose(np.sum(u*m['T'][:,None,:],axis=2),np.broadcast_to((-m['R']*m['slope'])[:,None],u.shape[:2]),atol=1e-10)
if __name__=='__main__': unittest.main()
