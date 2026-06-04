import mujoco
import mujoco.viewer
import numpy as np
import os

_script_dir = os.path.dirname(__file__)
m = mujoco.MjModel.from_xml_path(os.path.join(
    _script_dir, "../mujoco_menagerie/unitree_go1/scene.xml"))
d = mujoco.MjData(m)

# 站立值（来自 keyframe "home"）
HIP_STAND  = 0.9      # 髋
KNEE_STAND = -1.8     # 膝

# 正弦参数
FREQ = 2.0            # Hz（降频，先走稳）
AMP_HIP  = 0.1        # 髋振幅（缩小，先不翻）
AMP_KNEE = 0.15       # 膝振幅

# ctrl 顺序（对照 actuator 段）：
#   [FR_hip, FR_thigh, FR_calf, FL_hip, FL_thigh, FL_calf,
#    RR_hip, RR_thigh, RR_calf, RL_hip, RL_thigh, RL_calf]
#   每腿: 侧摆=0  髋=HIP  膝=KNEE

# 从 home 姿势起步
home_id = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_KEY, "home")
mujoco.mj_resetDataKeyframe(m, d, home_id)

with mujoco.viewer.launch_passive(m, d) as v:
    while v.is_running():
        mujoco.mj_step(m, d)

        t = d.time
        phase = 2 * np.pi * FREQ * t

        # FR 腿 — 相位 0
        d.ctrl[0] = 0
        d.ctrl[1] = HIP_STAND  + AMP_HIP  * np.sin(phase)
        d.ctrl[2] = KNEE_STAND + AMP_KNEE * np.sin(phase)

        # FL 腿 — 相位 π（与 FR 反相）
        d.ctrl[3] = 0
        d.ctrl[4] = HIP_STAND  + AMP_HIP  * np.sin(phase + np.pi)
        d.ctrl[5] = KNEE_STAND + AMP_KNEE * np.sin(phase + np.pi)

        # RR 腿 — 相位 π
        d.ctrl[6] = 0
        d.ctrl[7] = HIP_STAND  + AMP_HIP  * np.sin(phase + np.pi)
        d.ctrl[8] = KNEE_STAND + AMP_KNEE * np.sin(phase + np.pi)

        # RL 腿 — 相位 0
        d.ctrl[9]  = 0
        d.ctrl[10] = HIP_STAND  + AMP_HIP  * np.sin(phase)
        d.ctrl[11] = KNEE_STAND + AMP_KNEE * np.sin(phase)

        v.sync()
