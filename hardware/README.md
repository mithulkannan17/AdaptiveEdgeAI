# AuraForest Hardware Abstraction & Edge Node Layer (`hardware/`)

Hardware-independent sensor interfaces, deterministic simulation backends, and telemetry models connecting physical **ESP32-S3** deployments and offline test scenarios to the AuraForest Sentinel edge runtime.

---

## Module Overview

| File / Directory | Key Classes / Responsibilities |
| :--- | :--- |
| `sensors.py` | Abstract base classes (`MicrophoneSensor`, `BatterySensor`, `EnvironmentalSensor`, `LightSensor`, `VibrationSensor`, `GPSSensor`) and `HardwareSensorManager` aggregator. |
| `microphone.py` | `MicrophoneSensor` interface (mono `float32` PCM) and `DummyMicrophone` deterministic tone synthesizer. |
| `telemetry.py` | Standardized dataclasses (`LocationTelemetry`, `DeviceTelemetry`, `HardwareTelemetry`) with `.to_dict()` serialization. |
| `runtime.py` | `HardwareRuntimeResult` and runtime adapter flowing `Microphone -> PreProcessor -> EdgeRuntimeService -> EdgeController -> CADIE -> Telemetry -> Backend`. |
| `dummy/sensors.py` | Deterministic software sensor simulators (`DummyMicrophoneSensor`, `DummyBatterySensor`, `DummyEnvironmentalSensor`, `DummyLightSensor`, `DummyVibrationSensor`, `DummyGPSSensor`). |
| `dummy/scenarios.py` | `HardwareScenario` presets simulating field conditions without physical sensors attached. |

---

## Physical ESP32-S3 Firmware Mapping

The production edge firmware lives in [`../hardware.ino`](../hardware.ino) (`DEVICE_ID = "edge_node_telemetry_001"`):

| Sensor / Bus | ESP32-S3 GPIO / Address | Role |
| :--- | :--- | :--- |
| **INMP441** (I2S Mic) | `BCLK=4`, `WS=5`, `DIN=6` | 16 kHz / 16-bit / 5 s PCM capture |
| **MQ-2 / MQ-135** (Gas) | `GPIO 1` (MQ-2), `GPIO 2` (MQ-135) | Smoke, CO, and air-quality ADC1 readings |
| **DHT11** | `GPIO 14` | Temperature and humidity |
| **BH1750** | I2C `SDA=8`, `SCL=9` (`0x23`) | Ambient optical lux & Day/Night regime |
| **MAX17048** | I2C `SDA=8`, `SCL=9` (`0x36`) | LiPo battery percentage & cell voltage |
| **SW-420** | `GPIO 16` | Piezoelectric vibration / shock latch |
| **NEO-6M** | UART `RX=17`, `TX=18` | GPS coordinates & fix metadata |
| **MicroSD** | SPI `CS=10`, `MOSI=11`, `SCK=12`, `MISO=13` | Offline `/telemetry_log.jsonl` failover |
| **Status LEDs** | `GPIO 21` (Green), `GPIO 38` (Red) | Operational heartbeat & threat strobe |

Telemetry JSON payloads are posted to `/api/v1/hardware/readings`, and 5-second PCM16 audio buffers are posted to `/api/v1/edge/audio`.

---

## Running Hardware Tests

```powershell
.\.venv\Scripts\pytest tests/hardware -q
```
