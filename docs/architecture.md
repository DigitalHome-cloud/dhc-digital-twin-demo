# Architecture

## Overview

```
┌─────────────────┐     ┌──────────────┐     ┌──────────────────┐
│  house_model/   │────>│ generate_    │────>│ webots/worlds/   │
│  YAML files     │     │ world.py     │     │ pavillon.wbt     │
└─────────────────┘     └──────────────┘     └────────┬─────────┘
                                                       │
                                                       │ Webots API
                                                       v
                                              ┌──────────────────┐
                                              │ Webots R2025a    │
                                              │ (3D simulation)  │
                                              └────────┬─────────┘
                                                       │
                                                       │ webots_ros2_driver
                                                       v
                                              ┌──────────────────┐
                                              │ device_bridge    │
                                              │ (ROS 2 node)     │
                                              └────────┬─────────┘
                                                       │
                                              ROS 2 topics
                                              /house/{floor}/{room}/...
```

## Components

### House Model (YAML)

Platform-agnostic definitions:
- `house.yaml` — Room layout, dimensions, connectivity (doors/windows)
- `electrical.yaml` — Circuits, breakers, devices per NF C 15-100

These files use the same vocabulary as the DigitalHome.Cloud semantic ontology (RealEstate, Room, Circuit, Sensor).

### World Generator

`scripts/generate_world.py` reads the YAML and produces a Webots `.wbt` file:
- Walls as `Solid` nodes with `Box` geometry
- Floors as flat `Solid` boxes
- Lights as `PointLight` + emissive spheres
- Garden with `SimpleTree` PROTOs

The generator is deterministic — same YAML always produces the same world.

### Webots Simulation

The `.wbt` world runs in Webots R2025a. Device nodes (lights, sensors) are standard Webots nodes that can be controlled via the Webots API or `webots_ros2_driver`.

### ROS 2 Device Bridge

`device_bridge.py` maps Webots device nodes to ROS 2 topics:
- Publishes device states at 10 Hz
- Subscribes to command topics for actuators
- Configuration in `config/devices.yaml`

Topic naming: `/house/{floor}/{room}/{device_type}/{device_id}/{state|command}`

## Data Flow

1. User edits YAML house model
2. `generate_world.py` produces `.wbt`
3. Webots loads the world and simulates physics
4. `device_bridge` reads device states from Webots, publishes to ROS 2
5. External nodes (dashboards, automation) subscribe/publish via ROS 2
6. Commands flow back through `device_bridge` to Webots actuators
