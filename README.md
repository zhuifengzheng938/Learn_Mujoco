# MuJoCo 学习笔记

> 创建日期: 2026-05-26
> 环境: Ubuntu 22.04 / ROS2 Humble / Python 3.10 / MuJoCo 3.8.1

---

## 环境配置

```bash
# 安装 MuJoCo
pip install mujoco -i https://pypi.tuna.tsinghua.edu.cn/simple

# 依赖（已安装）
#   - glfw (窗口)
#   - PyOpenGL (渲染)
#   - Pillow (截图)
```

### 硬件情况

| 项目 | 配置 | 备注 |
|------|------|------|
| GPU | RTX 5060 Laptop (8GB) | Blackwell 架构 |
| RAM | 30 GB | |
| 驱动 | 595.71 | CUDA 驱动 13.2 |

> **注意:** RTX 5060 是 Blackwell 架构（Compute Capability 12.0），与 Isaac Sim 4.x 不兼容。Isaac Sim 5.x 支持但显存不够（需 16GB）。因此仿真学习路径确定为 **MuJoCo**。

---

## 第一步：安装 & 打开可视化窗口 ✅

### MuJoCo 自带模型路径

```
~/.local/lib/python3.10/site-packages/mujoco/testdata/model.xml
~/.local/lib/python3.10/site-packages/mujoco/testdata/msh.xml
```

### 打开可视化窗口

```bash
# 带模型打开（推荐）
python3 -m mujoco.viewer --mjcf ~/.local/lib/python3.10/site-packages/mujoco/testdata/model.xml

# 不带模型（空窗口，可拖入 xml 文件）
python3 -m mujoco.viewer
```

### 可视化窗口操作

| 操作 | 功能 |
|------|------|
| 鼠标拖拽 | 旋转视角 |
| 右键拖拽 | 平移视角 |
| 滚轮 | 缩放 |
| 空格 | 暂停/继续仿真 |
| ESC | 关闭窗口 |

### 原生 Python API（viewer.py，DeepMind 官方）

```python
import mujoco
import mujoco.viewer

# 方式一：launch — 阻塞式，窗口关闭后代码才继续
m = mujoco.MjModel.from_xml_path("model.xml")
d = mujoco.MjData(m)
mujoco.viewer.launch(m, d)

# 方式二：launch_passive — 非阻塞，可边仿真边控制
with mujoco.viewer.launch_passive(m, d) as v:
    while v.is_running():
        mujoco.mj_step(m, d)
        v.sync()

# 方式三：命令行直接加载
# launch_from_path("model.xml")
```

### 官方学习资源

| 资源 | 链接 |
|------|------|
| 官方文档 | https://mujoco.readthedocs.io/en/stable/overview.html |
| Playground（浏览器试玩） | https://playground.mujoco.org/ |
| GitHub Python 示例 | https://github.com/google-deepmind/mujoco/tree/main/python/examples |

---

## 第二步：ROS2 + MuJoCo 集成 🔲

> 下次学习内容

### 方案

使用 `dfki-ric/mujoco_ros2_control`，它提供一个 `ros2_control` 硬件接口，支持：
- URDF 直接转 MJCF（无需手动转换）
- 关节状态发布（`joint_states`）
- 控制指令接收（`cmd_vel`, 关节位置/速度/力矩控制）
- 传感器：力/力矩、位姿、相机

### 安装步骤（待执行）

```bash
sudo apt install ros-humble-urdf ros-humble-xacro \
  ros-humble-rviz2 ros-humble-ros2-control ros-humble-ros2-controllers

cd ~/ros_ws/src
git clone https://github.com/dfki-ric/mujoco_ros2_control
cd ~/ros_ws
colcon build
```

---

## 第三步：MuJoCo + Gymnasium 强化学习 🔲

> 待实施

### 路线

```bash
pip install gymnasium
```

- 使用 MuJoCo 内建环境（Ant, Humanoid, HalfCheetah 等）
- 用 Stable-Baselines3 (SB3) 训练 PPO/SAC 策略
- 自定义 MuJoCo 环境用于自己的机器人

---

## 后续计划

- [ ] 1. MuJoCo 基础使用：MJCF 模型语法、关节/驱动/传感器
- [ ] 2. 搭建 `mujoco_ros2_control`，跑通 ROS2 话题通信
- [ ] 3. 在 RViz 中可视化 MuJoCo 仿真的机器人
- [ ] 4. 用 `ros2_control` 发送控制指令驱动机器人
- [ ] 5. 用 Gymnasium + SB3 训练强化学习策略
- [ ] 6. 结合 ROS2，在仿真中部署 RL 策略导航
# Learn_Mujoco
