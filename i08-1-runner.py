import dodal.beamlines.i08_1 as bl08j
from bluesky import RunEngine
from ophyd_async.plan_stubs import ensure_connected

from imaging_bluesky.beamlines.i08_1.plans import panda_scan

RE = RunEngine()

panda = bl08j.panda1(path_provider=bl08j.path_provider())
detector = bl08j.andor_detector(path_provider=bl08j.path_provider())
pmac = bl08j.scanning_pmac()
combined = bl08j.scanning_combined()
coarse = bl08j.scanning_coarse()
pgm = bl08j.pgm()
synchrotron = bl08j.synchrotron()

RE(ensure_connected(panda, detector, pmac, combined, coarse, pgm, synchrotron))

RE(
    panda_scan(
        start=0,
        start_slow=0,
        stop=0.005,
        stop_slow=-0.005,
        exposure=1,
        num_fast=10,
        num_slow=10,
        pmac=pmac,
        detector=detector,
        panda=panda,
        scanning_coarse=coarse,
        scanning_combined=combined,
        pgm=pgm,
        synchrotron=synchrotron,
    )
)
