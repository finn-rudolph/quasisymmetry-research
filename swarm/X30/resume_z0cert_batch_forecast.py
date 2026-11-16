"""Serial exact-input preparation and modular kernel-order forecasts only."""
import runpy,sys,time
start=time.time();base='swarm/X30/'
sys.argv=[base+'resume_z0cert_boundary_exact.py'];runpy.run_path(sys.argv[0],run_name='__main__')
for shift in [0,1,3,-2]:
    sys.argv=[base+'resume_z0cert_kernel_prepare.py','--shift',str(shift)];runpy.run_path(sys.argv[0],run_name='__main__')
for shift,kind in [(0,'degree'),(0,'valuation'),(1,'valuation'),(3,'valuation'),(-2,'valuation')]:
    prefix='resume_z0cert_shift'+str(shift).replace('-','m')
    sys.argv=[base+'cert_factor_kernel.py','--prefix',prefix,'--source','minor','--pair','012_013','--kind',kind,'--prime','32003','--order','24'];runpy.run_path(sys.argv[0],run_name='__main__')
print('FORECAST_BATCH_FINISHED',time.time()-start,flush=True)
