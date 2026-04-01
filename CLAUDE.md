# CLAUDE.md

This file provides guidance to Claude Code when working in this repository.

## Project Overview

**dhc-digital-twin-demo** is a public demo showing how to create a Webots 3D digital twin of a residential house, integrated with ROS 2 for smart-home device simulation. Part of the [DigitalHome.Cloud](https://portal.digitalhome.cloud) platform.

## Structure

```
house_model/          YAML definitions (rooms, electrical circuits)
webots/worlds/        Webots .wbt world files
webots/protos/        Custom PROTO definitions (future)
webots/controllers/   Webots controller scripts (future)
ros2_package/         ROS 2 ament_python package (smarthome_twin)
scripts/              Build/generation scripts
docs/                 Architecture and how-to docs
```

## The Example House

Pavillon Rue des Cigales, Morsang-sur-Seine — a 2-story French residential house:
- Ground floor: Séjour, Cuisine, Cellier, Entrée, WC, Garage, Terrasse
- First floor: 3 Chambres, Salle de bains, Escalier
- Electrical: 230V mono, 9kVA, NF C 15-100
- SmartHome ID: `FR-DEMO`

## Key Commands

```bash
# Generate Webots world from YAML
python3 scripts/generate_world.py \
    --house house_model/house.yaml \
    --electrical house_model/electrical.yaml \
    --output webots/worlds/pavillon.wbt

# Open in Webots
webots webots/worlds/pavillon.wbt

# Build ROS 2 package (from a colcon workspace)
# Symlink or copy ros2_package/ into your workspace src/
colcon build --packages-select smarthome_twin

# Launch ROS 2 bridge
ros2 launch smarthome_twin demo.launch.py
```

## Dependencies

- Webots R2025a
- ROS 2 Kilted Kaiju (Ubuntu 24.04)
- Python 3: `pyyaml`
- ROS 2: `webots_ros2_driver`, `rclpy`, `std_msgs`, `sensor_msgs`

## ROS 2 Topic Convention

`/house/{floor}/{room}/{device_type}/{device_id}/{state|command}`

Examples:
- `/house/rdc/sejour/light/L1/state` (Bool)
- `/house/etage/chambre1/light/L8/command` (Bool)

## Conventions

- Room IDs in YAML match across `house.yaml`, `electrical.yaml`, and `devices.yaml`
- World generation is reproducible: edit YAML, re-run `generate_world.py`
- No sensitive data — this is a public demo repo
