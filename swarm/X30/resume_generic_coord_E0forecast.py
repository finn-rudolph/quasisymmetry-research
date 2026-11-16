"""Serial shifted-input preparation and modular forecasts for E0 R13."""
import runpy,sys,time
start=time.time();base='swarm/X30/'
for shift in ['0','1','2/5','1/3']:
    sys.argv=[base+'resume_generic_coord_E0kernel.py','--pair','13','--shift',shift];runpy.run_path(sys.argv[0],run_name='__main__')
    prefix='resume_generic_coord_E0r13_shift'+shift.replace('/','d')
    sys.argv=[base+'cert_factor_kernel.py','--prefix',prefix,'--source','minor','--pair','0_1','--kind','valuation','--prime','32003','--order','20'];runpy.run_path(sys.argv[0],run_name='__main__')
print('E0_FORECASTS_DONE',time.time()-start,flush=True)
