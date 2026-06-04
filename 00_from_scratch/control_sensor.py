import mujoco                                                                   
import mujoco.viewer                                                            
import numpy as np       

m = mujoco.MjModel.from_xml_path("/home/ubuntu22/learn_mujoco/mujoco_menagerie/unitree_go1/go1.xml")       
d = mujoco.MjData(m)  

with mujoco.viewer.launch_passive(m, d) as v:    
        angle_sid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SENSOR, "angle")  #找名字为“angle”的sensor
        angle_addr = m.sensor_adr[angle_sid]

        angvel_sid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SENSOR, "angvel")
        angvel_addr = m.sensor_adr[angvel_sid]

        quat_sid = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SENSOR, "pose")
        quat_addr = m.sensor_adr[quat_sid] 

        kp = 5.0
        kd = 1.0


        while v.is_running():
            mujoco.mj_step(m,d)
            d.ctrl[0] = kp*(np.pi - d.qpos[0] - kd*d.qvel[0])
            angle_val = d.sensordata[angle_addr]
            angvel_val = d.sensordata[angvel_addr]
            quat_val = d.sensordata[quat_addr : quat_addr + 4]
            print("angvel",angvel_val)
            print("devl",d.qvel[0])
            print("angle",angle_val)
            print("dpos",d.qpos[0])
            print("quat",quat_val)
            v.sync()