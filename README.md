# qos_demo_visual

Pacote ROS 2 (Foxy) para demonstrar QoS/DDS de forma visual no RViz2, usando dados do Prius sim (PointCloud2) e exemplos de mismatch vs fix (código e RViz).

## Requisitos
- ROS 2 Foxy
- RViz2
- (opcional) Simulação Prius do OSRF car demo para gerar os tópicos de entrada

## Build (colcon)
Dentro de um workspace:
```bash
mkdir -p ~/ws_qos/src
cd ~/ws_qos/src
git clone https://github.com/SEU_USUARIO/qos_demo_visual.git
cd ~/ws_qos
rosdep install -y --from-paths src --ignore-src --rosdistro foxy
colcon build
source install/setup.bash
ros2 launch qos_demo_visual qos_prius_qos_demo.launch.py consumer_sub_rel:=reliable
# depois:
ros2 launch qos_demo_visual qos_prius_qos_demo.launch.py consumer_sub_rel:=best_effort

Depois você troca `SEU_USUARIO` pelo seu usuário do GitHub (ou deixa genérico).

---

## 5) Adicione arquivos e faça o primeiro commit
```bash
git add .
git commit -m "Initial public release of qos_demo_visual (ROS 2 Foxy QoS demo)"

