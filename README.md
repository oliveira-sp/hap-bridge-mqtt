# hap-bridge-mqtt

A lightweight HomeKit ↔ MQTT bridge built on top of **HAP-python**.  
It exposes MQTT-based accessories as native HomeKit devices with minimal requirements on the accessory side.

The bridge listens for MQTT discovery announcements, creates HomeKit accessories dynamically, synchronizes state in both directions, and does not require static configuration files.


## Overview

```
HomeKit ⇄ HAP-python Bridge ⇄ MQTT Broker ⇄ Accessories
```


- The bridge acts as a HomeKit Bridge accessory.
- Accessories announce themselves via MQTT.
- The bridge syncs state both ways between HomeKit and MQTT.


## Features

- Automatic accessory discovery
- Dynamic HomeKit accessory creation/removal
- State synchronization: HomeKit ↔ MQTT
- Lightweight MQTT topic schema


## Requirements

- Python 3.10+
- HAP-python
- paho-mqtt
- MQTT broker (e.g., Mosquitto)

Install dependencies:

```bash
pip install -r requirements.txt
```

## Quick Start

Run the bridge:

```bash
python -m hap-bridge-mqtt
```

Example MQTT discovery message:

```json
{
  "unique_id": "lamp1",
  "name": "Living Room Lamp",
  "services": [
    {
      "type": "Lightbulb",
      "characteristics": ["On"]
    }
  ]
}
```

Published to:

```
homekit/discovery/lamp1
```

The bridge will create the HomeKit accessory automatically.


## License

This project is licensed under the MIT License. See the [LICENSE](./LICENSE) file for details.

