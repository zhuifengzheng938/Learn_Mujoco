import mujoco                                                                   
import mujoco.viewer                                                            
import numpy as np       

m = mujoco.MjModel.from_xml_path("00_from_scratch/first.xml")       
d = mujoco.MjData(m)  

with mujoco.viewer.launch_passive(m, d) as v:    

    d.ctrl[0] = 2.0
    while v.is_running():
        mujoco.mj_step(m,d)
        v.sync()