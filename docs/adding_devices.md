# Adding New Smart Device Types

## Steps

### 1. Define the device in `electrical.yaml`

Add a new device entry under the appropriate circuit:

```yaml
- id: Q_new
  type: sensors
  breaker_a: 10
  conductor_mm2: 1.5
  rooms: [sejour]
  devices:
    - room: sejour
      type: temperature_sensor
      id: T1
```

### 2. Add world generation support

In `scripts/generate_world.py`, create a node function:

```python
def sensor_node(name, x, y, z, sensor_type='generic'):
    return f'''Solid {{
  translation {x:.2f} {y:.2f} {z:.2f}
  name "{name}"
  children [
    Shape {{
      appearance PBRAppearance {{
        baseColor 0.3 0.3 0.8
        metalness 0.5
      }}
      geometry Cylinder {{
        radius 0.03
        height 0.05
      }}
    }}
  ]
}}
'''
```

Then call it from `generate_world()` when processing the matching circuit type.

### 3. Register in the ROS 2 device config

Add the device to `ros2_package/config/devices.yaml`:

```yaml
- id: T1
  floor: rdc
  room: sejour
  type: temperature
  actuator: false
  webots_node: sensor_T1_sejour
```

### 4. Handle the message type in device_bridge.py

The bridge already maps types to ROS 2 message types:
- `light`, `socket` -> `Bool`
- `temperature`, `humidity`, `power` -> `Float32`

For a new type, add it to the `_msg_type()` method.

### 5. Regenerate and test

```bash
python3 scripts/generate_world.py \
    --house house_model/house.yaml \
    --electrical house_model/electrical.yaml \
    --output webots/worlds/pavillon.wbt

# Rebuild ROS 2 package
cd ~/ros2_ws && colcon build --packages-select smarthome_twin
source install/setup.bash

# Check the new topic appears
ros2 launch smarthome_twin demo.launch.py
ros2 topic list | grep temperature
```

## Supported Device Types

| Type | ROS 2 Msg | Direction | Example |
|------|-----------|-----------|---------|
| `light` | `Bool` | Bidirectional | Ceiling light on/off |
| `socket` | `Bool` | Bidirectional | Smart socket on/off |
| `temperature` | `Float32` | Publish only | Room temperature sensor |
| `humidity` | `Float32` | Publish only | Bathroom humidity sensor |
| `power` | `Float32` | Publish only | Circuit power meter |
