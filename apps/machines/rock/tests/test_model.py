import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from rock_model import *

class TestRock(unittest.TestCase):
    def test_rest_and_topology(self):
        m=lattice(); s=initial(m)
        self.assertEqual((m.n,len(m.bonds)),(20,43))
        t,b=step(m,s)
        self.assertEqual((t.x,t.v,t.intact,b),(s.x,s.v,s.intact,()))
    def test_internal_force_balance(self):
        m=lattice(); s=initial(m,strain=.02)
        f=forces(m,s.x,s.intact)
        for d in (0,1): self.assertAlmostEqual(sum(x[d] for x in f),0,places=12)
    def test_irreversible_break_and_energy(self):
        m=Model(((0.,0.),(1.,0.)),(Bond(0,1,1.,1.,.05),),(0,1),damping=0.)
        s=initial(m,strain=.1)
        t,b=step(m,s)
        self.assertEqual(b,(0,)); self.assertEqual(t.intact,(False,))
        self.assertGreater(t.fracture,0)
        u,b=step(m,t)
        self.assertEqual(b,()); self.assertEqual(u.intact,(False,)); self.assertEqual(t.fracture,u.fracture)
    def test_damped_isolated(self):
        m,ss,r=simulate('isolated')
        self.assertLess(energy(m,ss[-1]),energy(m,ss[0]))
        self.assertEqual(r[-1]['intact'],43)
        self.assertTrue(all(b.damp>=a.damp for a,b in zip(ss,ss[1:])))
        self.assertLess(max(abs(a['residual']) for a in r),1e-5)
    def test_causal_cut_control_bidirectional(self):
        for full,cut,far in [('kick_full','kick_cut','right_v'),('kick_reverse','kick_reverse_cut','left_v')]:
            _,_,a=simulate(full); _,_,b=simulate(cut)
            self.assertGreater(max(r[far] for r in a),.05)
            self.assertLess(max(r[far] for r in b),1e-12)
            self.assertEqual(b[-1]['components'],2)
    def test_matched_loading_and_refinement(self):
        _,_,a=simulate('pulse_elastic'); _,_,b=simulate('pulse_brittle')
        first=next(i for i,r in enumerate(b) if r['broken'])
        self.assertEqual(a[:first],b[:first])
        self.assertEqual(a[-1]['intact'],43)
        self.assertEqual(b[-1]['intact'],28)
        self.assertEqual(b[-1]['components'],4)
        self.assertTrue(all(y['intact']<=x['intact'] for x,y in zip(b,b[1:])))
        _,_,c=simulate('pulse_brittle',dt=.01)
        self.assertEqual(c[-1]['intact'],b[-1]['intact'])
        self.assertLess(max(abs(r['residual']) for r in c),.6*max(abs(r['residual']) for r in b))
if __name__=='__main__': unittest.main()
