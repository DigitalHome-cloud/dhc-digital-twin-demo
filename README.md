# DHC Digital Twin Demo

A Webots 3D digital twin of a residential house with ROS 2 integration for smart-home device simulation. Part of the [DigitalHome.Cloud](https://portal.digitalhome.cloud) platform.

## What is this?

This repo demonstrates how to:
1. Define a house and its electrical installation in YAML
2. Generate a 3D Webots world from those definitions
3. Bridge smart-home devices (lights, sensors) to ROS 2 topics

The example house is a 2-story French pavillon (Rue des Cigales, Morsang-sur-Seine) with full NF C 15-100 electrical specifications.

## Quick Start

### Prerequisites

- [Webots R2025a](https://cyberbotics.com/doc/guide/installation-procedure)
- [ROS 2 Kilted Kaiju](https://docs.ros.org/en/kilted/Installation.html) (Ubuntu 24.04)
- Python 3 with `pyyaml` (`pip install pyyaml`)

### Generate and view the world

```bash
# Generate the Webots world from YAML definitions
python3 scripts/generate_world.py \
    --house house_model/house.yaml \
    --electrical house_model/electrical.yaml \
    --output webots/worlds/pavillon.wbt

# Open in Webots
webots webots/worlds/pavillon.wbt
```

### ROS 2 integration

```bash
# Symlink the package into your ROS 2 workspace
ln -s $(pwd)/ros2_package ~/ros2_ws/src/smarthome_twin

# Build
cd ~/ros2_ws && colcon build --packages-select smarthome_twin
source install/setup.bash

# Launch the device bridge
ros2 launch smarthome_twin demo.launch.py

# In another terminal — check topics
ros2 topic list | grep /house/

# Toggle a light
ros2 topic pub /house/rdc/sejour/light/L1/command std_msgs/msg/Bool "data: true" --once
```

## Repository Structure

```
house_model/
  house.yaml              Room definitions (dimensions, doors, windows)
  electrical.yaml         Electrical circuits (breakers, devices per room)

webots/
  worlds/pavillon.wbt     Generated Webots world

ros2_package/             ROS 2 ament_python package
  smarthome_twin/
    device_bridge.py      Bridges Webots devices <-> ROS 2 topics
  launch/demo.launch.py   Launch file
  config/devices.yaml     Device-to-topic mapping

scripts/
  generate_world.py       YAML -> .wbt generator

docs/
  architecture.md         How the pieces fit together
  adding_devices.md       How to add new smart device types
```

## The Example House

**Pavillon Rue des Cigales** — SmartHome ID: `FR-DEMO`

| Floor | Rooms |
|-------|-------|
| Ground (RdC) | Séjour, Cuisine, Cellier, Entrée, WC, Garage, Terrasse |
| First (Étage) | Chambre 1, Chambre 2, Chambre 3, Salle de bains, Escalier |

Electrical: 230V monophase, 9 kVA / 45A contract, TT earthing, NF C 15-100 compliant.

## ROS 2 Topics

Topic convention: `/house/{floor}/{room}/{device_type}/{device_id}/{state|command}`

| Topic | Type | Description |
|-------|------|-------------|
| `/house/rdc/sejour/light/L1/state` | `Bool` | Living room light state |
| `/house/rdc/sejour/light/L1/command` | `Bool` | Living room light control |
| `/house/rdc/cuisine/light/L2/state` | `Bool` | Kitchen light state |
| `/house/etage/chambre1/light/L8/state` | `Bool` | Bedroom 1 light state |

## Extending

- Edit `house_model/house.yaml` to change room layout
- Edit `house_model/electrical.yaml` to add circuits/devices
- Re-run `generate_world.py` to regenerate the world
- See [docs/adding_devices.md](docs/adding_devices.md) for adding new device types

## Part of DigitalHome.Cloud

This demo integrates with the broader [DigitalHome.Cloud](https://portal.digitalhome.cloud) platform which provides:
- **Portal** — SmartHome management dashboard
- **Designer** — Visual home configuration tool
- **Modeler** — Semantic ontology editor (RealEstate, Room, Circuit, Sensor classes)

The SmartHome ID (`FR-DEMO`) connects this digital twin to the platform's data model.

## License

MIT — see [LICENSE](LICENSE)
