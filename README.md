# 🌲 AuraForest Sentinel — Adaptive Edge AI Bio-Defense & Intelligence Platform

[![Live Demo](https://img.shields.io/badge/🌐_Live_Deployment-auraforest--sentinel.streamlit.app-00dfa2?style=for-the-badge&logo=streamlit&logoColor=white)](https://auraforest-sentinel.streamlit.app/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11-3776ab?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Hardware](https://img.shields.io/badge/Hardware-ESP32--S3%20%7C%20Octal%20PSRAM-E7352C?style=for-the-badge&logo=espressif&logoColor=white)](https://www.espressif.com/)
[![Tests](https://img.shields.io/badge/Tests-272%20Passed%20(100%25)-brightgreen?style=for-the-badge&logo=pytest&logoColor=white)](docs/results.md)

> **Autonomous Multimodal Edge AI Sentinel for Real-Time Bioacoustic Threat Classification, Gas Anomaly Corroboration, Open-Set Species Discovery, and Tactical Field Ranger Incident Response.**

🔗 **Official Web Command Center:** [https://auraforest-sentinel.streamlit.app/](https://auraforest-sentinel.streamlit.app/)

---

## 📑 Table of Contents
- [🌟 Key Highlights & Live System](#-key-highlights--live-system)
- [🏗️ System Architecture](#️-system-architecture)
- [🔬 Core AI & Intelligence Engines](#-core-ai--intelligence-engines)
  - [1. Noise-Robust Environmental Sound Classification (ESC)](#1-noise-robust-environmental-sound-classification-esc)
  - [2. CADIE Multimodal Decision Intelligence](#2-cadie-multimodal-decision-intelligence)
  - [3. Open-Set Unknown Discovery (DBSCAN + Embeddings)](#3-open-set-unknown-discovery-dbscan--embeddings)
- [⚡ Edge Hardware & Sensor Pinout Architecture](#-edge-hardware--sensor-pinout-architecture)
- [🗺️ Tactical Radar, Geolocation & Field Operations](#️-tactical-radar-geolocation--field-operations)
- [🛡️ Security, Authentication & Role-Based Access (RBAC)](#️-security-authentication--role-based-access-rbac)
- [📧 Live Multi-Channel Notification & SMTP Delivery](#-live-multi-channel-notification--smtp-delivery)
- [🚀 Quick Start & Local Execution](#-quick-start--local-execution)
- [☁️ Production Deployment](#️-production-deployment)
- [🧪 Scientific Benchmarks & Test Suite](#-scientific-benchmarks--test-suite)
- [📜 Documentation Index](#-documentation-index)

---

## 🌟 Key Highlights & Live System

AuraForest Sentinel bridges low-power microcontroller hardware with deep neural networks and real-time geospatial intelligence to protect rainforests, tiger corridors, and national parks against illegal deforestation, wildlife poaching, and wildfires.

- 🌐 **Live Web Application**: Access full command telemetry, radar, and citizen portals instantly at [https://auraforest-sentinel.streamlit.app/](https://auraforest-sentinel.streamlit.app/).
- 🪚 **Acoustic Threat Detection**: Real-time classification of chainsaws, gunshots, heavy vehicle transit, intrusive voices, and fire crackle with sub-100ms latency.
- 🧪 **Multimodal Gas & Seismic Corroboration**: Cross-verifies acoustic events against MQ-2 (smoke), MQ-135 (CO/air quality), and SW-420 (piezoelectric shock) to reject weather-induced false alarms (>88.5% reduction).
- 🧭 **High-Accuracy Geolocation & Sanctuary Radar**: Integrated HTML5 GPS Sentry captures live ranger and citizen coordinates with pulsing animated emergency shockwave HUDs.
- 🚨 **Emergency Strobe & Push Dispatch**: Simultaneous dispatch to on-board ESP32 LED strobes, mobile phone notification bars (HTML5 Web Push / ntfy.sh), base station webhooks, and SMTP emails.
- 📡 **Live Hardware Telemetry API & Seamless UI Updates**: Dedicated `/api/v1/hardware/readings` REST bridge streams live ESP32-S3 sensor snapshots to both local and Streamlit Cloud dashboards using `@st.fragment` in-place rendering (zero page flicker), backed by automatic Cloudflare HTTP/2 tunnel synchronization (`run_system.py`).
- 💾 **Fail-Safe Offline Persistence**: Automatically flushes unsent edge telemetry to on-board MicroSD SPI storage (`/telemetry_log.jsonl`) when cellular/Wi-Fi is disconnected.

---

## 🏗️ System Architecture

```mermaid
graph TD
    subgraph EdgeHardware ["ESP32-S3 Sentinel Hardware Node"]
        INMP441["INMP441 MEMS Mic (I2S DMA 16kHz)"]
        DHT11["DHT11 (Temp / Humidity)"]
        BH1750["BH1750 (Lux Ambient Light)"]
        MAX17048["MAX17048 (LiPo Fuel Gauge)"]
        SW420["SW-420 (Vibration ISR GPIO16)"]
        MQ2["MQ-2 Smoke / Gas (ADC1 GPIO1)"]
        MQ135["MQ-135 Air Quality (ADC1 GPIO2)"]
        NEO6M["NEO-6M GPS (UART RX/TX)"]
        SDCard["MicroSD Card (SPI Failover)"]
        FirmwareCore["ESP32-S3 Firmware (hardware.ino)"]
        
        INMP441 --> FirmwareCore
        DHT11 --> FirmwareCore
        BH1750 --> FirmwareCore
        MAX17048 --> FirmwareCore
        SW420 --> FirmwareCore
        MQ2 --> FirmwareCore
        MQ135 --> FirmwareCore
        NEO6M --> FirmwareCore
        FirmwareCore -.-> SDCard
    end

    subgraph BackendGateway ["FastAPI Intelligence Backend (Port 8000)"]
        RESTRouter["REST API Gateway (main.py)"]
        AudioPipeline["Audio DSP & Denoising Engine"]
        ESCModel["MobileNetV3 Acoustic Classifier"]
        GasInterpreter["Gas Sensor Interpreter"]
        CADIE["CADIE Decision Intelligence (cadie.py)"]
        UnknownMgr["Unknown Discovery Manager"]
        DBSCAN["DBSCAN Latent Clusterer"]
        DBLayer["SQLite 3 Storage (database.py)"]
        AlertDispatch["Emergency Alert Dispatcher"]
        EmailSvc["SMTP Email & OTP Relay"]

        RESTRouter --> AudioPipeline
        RESTRouter --> GasInterpreter
        AudioPipeline --> ESCModel
        ESCModel --> CADIE
        GasInterpreter --> CADIE
        ESCModel --> UnknownMgr
        UnknownMgr --> DBSCAN
        CADIE --> AlertDispatch
        CADIE --> DBLayer
        AlertDispatch --> EmailSvc
    end

    subgraph SentinelUI ["Streamlit Tactical Command Center"]
        LiveRadar["Tactical Radar & Pydeck Map"]
        CADIEView["CADIE Decision & Triage HUD"]
        SpectrumVis["32-Band FFT & Log-Mel Spectrogram"]
        RangerMgmt["Ranger & Citizen Management"]
        CitizenPortal["Public Tip & Geotagged Reporting"]
        IncidentsLog["Resolved Incidents Historical Audit"]
    end

    FirmwareCore --> RESTRouter
    DBLayer --> SentinelUI
    RESTRouter --> SentinelUI
```

---

## 🔬 Core AI & Intelligence Engines

### 1. Noise-Robust Environmental Sound Classification (ESC)
- **Stationary Spectral Subtraction**: Conservative adaptive denoising in `edge/noise_robustness.py` (`n_fft=1024`, `hop_length=256`, `subtraction_strength=0.85`, `gain_floor=0.25`) suppresses persistent forest rain, wind, and stream noise while protecting transient threat cues.
- **Log-Mel Feature Extraction**: `PreProcessor` (`inference/preprocessor.py`) standardizes 5-second mono 16 kHz audio (`n_mels=128`, `n_fft=1024`, `hop_length=512`, `20 Hz–8,000 Hz`, peak + z-score normalization).
- **Deep Acoustic Classifier**: `MobileNetV3Small` (`mobilenet_v3_small`, with `aura_cnn` also supported in `ModelLoader`) delivering class probabilities $P(C)$ and 128D latent embeddings at sub-100ms latency.
- **Dynamic Context & Noise-Adaptive Effective Threshold**:
  Detection thresholds dynamically adapt to ambient noise and Day/Night light levels via BH1750 optical lux telemetry:
  $$\text{Threshold}_{\text{effective}} = \frac{\text{Base} \times \text{Noise} \times \text{Context}}{\text{Multiplier}}$$
  - **Night Regime ($\text{Lux} < 15\text{ lx}$)**: Context factor $0.82 \implies \text{Threshold} \approx 0.45$ (heightened nocturnal vigilance for illegal tree cutting and poaching).
  - **Bright Daylight ($\text{Lux} > 1500\text{ lx}$)**: Context factor $1.10 \implies \text{Threshold} \approx 0.60$ (diurnal noise suppression against canopy birds and insects).
  - **Natural Canopy ($15 - 1500\text{ lx}$)**: Context factor $1.00 \implies \text{Threshold} = 0.55$.

### 2. CADIE Multimodal Decision Intelligence
CADIE (*Context-Aware Decision Intelligence Engine*) implements **Confidence-First Primacy** combined with **Multimodal Sensor Corroboration**:

$$\text{Decision Score} = \max\left(C_{\text{threat}}, \; 0.52 \cdot C + 0.22 \cdot P_{\text{event}} + 0.12 \cdot E_{\text{env}} + 0.09 \cdot S_{\text{sens}} + 0.06 \cdot \Delta_{\text{gas}} + 0.08 \cdot V_{\text{latch}}\right)$$

| Threat Tier | Constituent Sounds | Threshold | Multimodal Behavior | Action |
| :--- | :--- | :---: | :--- | :--- |
| 🔥 **Fire** | Forest Fire, Flame Flare | $C \ge 70\%$ | Corroborated with MQ-2/135 gas slope ($dV/dt$) | `CRITICAL` $\rightarrow$ `DISPATCH_RANGERS` |
| 🪚 **Logging** | Chainsaw, Drill, Saw | $C \ge 70\%$ | Corroborated with SW-420 vibration latch | `CRITICAL` $\rightarrow$ `DISPATCH_RANGERS` |
| 🚗 **Vehicles** | Heavy Diesel Trucks, Motors | $C \ge 75\%$ | Elevated priority surveillance | `HIGH` $\rightarrow$ `INTERCEPT_VEHICLE` |
| 👤 **Human** | Intrusive Speech, Footsteps | $C \ge 75\%$ | Perimeter intrusion tracking | `HIGH` $\rightarrow$ `INVESTIGATE_INTRUSION` |
| 🌿 **Others** | Birds, Rain, Streams, Wind | Any | Passive ecological baseline logging | `LOW` $\rightarrow$ `MONITOR` |

### 3. Open-Set Unknown Discovery (DBSCAN + Embeddings)
- **Rejection Gating**: Audio events with low confidence ($< 0.65$) or low top-1/top-2 softmax margin ($< 0.15$) are rejected from closed-set classification.
- **Dense Embedding Extraction**: 128-dimensional latent vector extracted and cached with raw 160KB WAV audio.
- **Unsupervised DBSCAN Clustering**: Cosine-distance clustering ($\epsilon = 0.35$, `min_samples = 3`) groups novel sounds into discovery clusters for human ranger review.

---

## ⚡ Edge Hardware & Sensor Pinout Architecture

The ESP32-S3 N16R8 firmware ([`hardware.ino`](hardware.ino)) is optimized for continuous I2S DMA streaming, hardware ISR latching, non-blocking I2C polling, and ADC1 safe sampling (avoiding ADC2 Wi-Fi channel conflicts). Telemetry is posted to `/api/v1/hardware/readings` and 5 s PCM16 audio windows to `/api/v1/edge/audio`.

| Sensor / Module | Function | ESP32-S3 Pin | Protocol / Bus | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **INMP441** | MEMS Acoustic Mic | `GPIO 4` (BCLK / SCK)<br>`GPIO 5` (WS / LCK)<br>`GPIO 6` (DIN / SD) | I2S DMA Master | 16 kHz, 16-bit Mono, 5 s (`160 KB`) buffer in Octal PSRAM |
| **MQ-2** | Smoke & Combustible Gas | `GPIO 1` | Analog (ADC1) | Voltage-divided (`<= 3.3V`), safe during active Wi-Fi TX |
| **MQ-135** | Air Quality & Carbon Monoxide | `GPIO 2` | Analog (ADC1) | Baseline ratio $\Delta V / \Delta t$ anomaly tracking |
| **DHT11** | Temperature & Humidity | `GPIO 14` | 1-Wire Digital | Ambient micro-climate monitoring |
| **BH1750** | Ambient Light Lux | `GPIO 8` (SDA)<br>`GPIO 9` (SCL) | I2C (`0x23`) | Continuous high-resolution non-blocking mode |
| **MAX17048** | LiPo Battery Fuel Gauge | `GPIO 8` (SDA)<br>`GPIO 9` (SCL) | I2C (`0x36`) | State-of-charge (%) and precise cell voltage (V) |
| **SW-420** | Piezoelectric Vibration | `GPIO 16` | Hardware Interrupt (ISR) | Latches tree-felling / machinery shock events |
| **NEO-6M** | GPS Geolocation | `GPIO 17` (RX)<br>`GPIO 18` (TX) | UART Serial | NMEA `$GPRMC` / `$GPGGA` sentence parsing |
| **MicroSD Card** | Offline Failover Storage | `GPIO 10` (CS)<br>`GPIO 11` (MOSI)<br>`GPIO 12` (SCK)<br>`GPIO 13` (MISO) | SPI Bus | Writes `/telemetry_log.jsonl` when Wi-Fi is unreachable |
| **Status / Alert LEDs** | Visual Indicators | `GPIO 21` (Green)<br>`GPIO 38` (Red) | Digital Out | Status heartbeat & high-intensity threat strobe |

For Python hardware abstractions, dummy sensor simulators, and scenario testing, see [`hardware/README.md`](hardware/README.md). For acoustic preprocessing and model inference internals, see [`inference/README.md`](inference/README.md).

---

## 🗺️ Tactical Radar, Geolocation & Field Operations

The Command Center provides real-time situational awareness across forest reserves:

1. **High-Accuracy Geolocation Sentry**:
   - Captures live device coordinates via HTML5 `navigator.geolocation` with `enableHighAccuracy: true`.
   - Synchronizes logged-in Field Ranger GPS positions directly into the operational database.
2. **Interactive Tactical Radar Map**:
   - Built on Pydeck with 3D terrain tilt and multi-layer tactical overlays.
   - **Sentinel Nodes**: Bio-cyan hex markers with detailed battery and gas telemetry tooltips.
   - **Active Field Rangers**: Dynamic emerald markers showing ranger callsign, rank, and live status.
   - **Dispatched Citizen Reports**: Amber warning beacons with citizen tip images and incident descriptions.
   - **Pulsing Emergency Strobe Beacons**: Concentric dual red shockwaves (500m blast radius + 5px pulsing strobe ring) over active threats.
3. **Reserve Base Sector Selector**:
   - Sidebar dropdown with quick-anchor presets for major reserves:
     - 🐯 *Bandipur National Park, Karnataka* (`11.6664°N, 76.6291°E`)
     - 🐘 *Nagarhole Tiger Reserve, Karnataka* (`12.0314°N, 76.1207°E`)
     - 🦏 *Kaziranga National Park, Assam* (`26.5775°N, 93.1711°E`)
     - 🌿 *Mudumalai Tiger Reserve, Tamil Nadu* (`11.5623°N, 76.5345°E`)
     - 🐅 *Jim Corbett National Park, Uttarakhand* (`29.5300°N, 78.7747°E`)
     - 🌲 *Sundarbans Biosphere Reserve, West Bengal* (`21.9497°N, 89.1833°E`)
     - 📱 *Live Device GPS Sector* (Browser GPS Anchor)

---

## 🛡️ Security, Authentication & Role-Based Access (RBAC)

AuraForest implements a military-grade security architecture:

| Role | Access Level | Responsibilities | Default Login |
| :--- | :---: | :--- | :--- |
| 👑 **Chief Ranger** | **Level 5 (Master Admin)** | Full IoT surveillance, unit dispatch, ranger commissioning, model adaptation, resolved logs audit | `chief` / `auraadmin123` |
| 🛡️ **Field Ranger** | **Level 3 (Tactical Responder)** | Live radar positioning, incident acknowledgment, dispatch resolution, buddy tracking | Commissioned by Chief via SMTP |
| 👤 **Public Citizen** | **Level 1 (Eco-Observer)** | Environmental readings, geotagged incident reporting, camera photo uploads, OTP verification | Self Sign-Up with OTP |

- **Edge Token Verification**: ESP32 requests authenticated via `X-Device-Token` and `X-API-Key` headers.
- **Anti-Replay Protection**: Enforces 300-second timestamp freshness window to block packet replay attacks.
- **Anti-Spoofing Range Sanitization**: Boundary checks on all physical telemetry values before database insertion.

---

## 📧 Live Multi-Channel Notification & SMTP Delivery

- **Real SMTP Relay**: Dispatches HTML5 formatted emails via Gmail/Outlook STARTTLS (Port 587) or SSL (Port 465).
- **Citizen OTP Passcodes**: Automated 6-digit verification codes for secure citizen registration.
- **Ranger Commission Notices**: Official appointment letters with generated access credentials and tactical directives.
- **Chief Administrator Briefings**: Master access credentials and portal login instructions.
- **Mobile Notification Push**: Instant status bar pop-up notifications on Android/iOS via `ntfy.sh` with custom haptic vibration and synthesized siren sound.
- **Direct Web Access Buttons**: Every dispatched email includes direct action buttons linking directly to [https://auraforest-sentinel.streamlit.app/](https://auraforest-sentinel.streamlit.app/).

---

## 🚀 Quick Start & Local Execution

### 1. Clone Repository & Setup Virtual Environment
```bash
git clone https://github.com/mithulkannan17/AdaptiveEdgeAI.git
cd AdaptiveEdgeAI

# Windows
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Create `.env` file (or copy `.env.example`):
```ini
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASS=your-16-character-app-password
SMTP_FROM=your-email@gmail.com
PORTAL_URL=https://auraforest-sentinel.streamlit.app/
```

### 3. Launch the Complete System
```powershell
# 1-Click Unified Runner (Launches FastAPI + Streamlit + Cloudflare HTTP/2 Tunnel)
python run_system.py
```
When `cloudflared` is installed, `run_system.py` automatically starts an HTTP/2 Cloudflare Tunnel to port `8000` and syncs the public URL across `.tunnel_url`, `dashboard/app.py`, `dashboard/runtime_data_source.py`, and `hardware.ino`.

- 🌐 **Dashboard**: [http://localhost:8501](http://localhost:8501)
- 📡 **FastAPI Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
- 🔌 **Live Hardware Readings API**: [http://localhost:8000/api/v1/hardware/readings](http://localhost:8000/api/v1/hardware/readings)

---

## ☁️ Production Deployment

### Option 1: Streamlit Community Cloud (Current Live Host)
The live platform is deployed on Streamlit Cloud:
- **URL**: [https://auraforest-sentinel.streamlit.app/](https://auraforest-sentinel.streamlit.app/)
- Configured with `st.secrets` for SMTP authentication and automated continuous delivery on `git push origin main`.

### Option 2: Docker & Docker Compose
```bash
docker compose up --build -d
```

### Option 3: Render.com Cloud Web Service
- Build Command: `pip install -r requirements.txt`
- Start Command: `python run_system.py`
- Pre-configured with [`render.yaml`](file:///d:/user/Workspace/Major%20project/AuraForest/AdaptiveEdgeAI/render.yaml).

For comprehensive deployment instructions (Ubuntu VPS, Nginx SSL reverse proxy, systemd service), see [`DEPLOYMENT.md`](file:///d:/user/Workspace/Major%20project/AuraForest/AdaptiveEdgeAI/DEPLOYMENT.md).

---

## 🧪 Scientific Benchmarks & Test Suite

The AuraForest codebase maintains a **100% test pass rate** across all subsystems:

```text
============================= test session starts =============================
platform win32 -- Python 3.11.6, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\user\Workspace\Major project\AuraForest\AdaptiveEdgeAI
configfile: pytest.ini

........................................................................ [ 26%]
........................................................................ [ 52%]
........................................................................ [ 79%]
........................................................                 [100%]
======================== 272 passed, 2 warnings in 49.85s =====================
```

| Benchmark Metric | Empirical Result | Target | Status |
| :--- | :---: | :---: | :---: |
| **Noise-Robust Denoising Gain** | **$+27.1\%\text{ Conf Recovery}$** | $> 20\%$ | ✅ PASSED |
| **Chainsaw Detection Distance** | **$75\text{ m (82.1\% Conf)}$** | $\ge 40\text{ m}$ | ✅ PASSED |
| **False Alarm Reduction** | **$> 88.5\%\text{ Rejection}$** | $> 80\%$ | ✅ PASSED |
| **End-to-End Edge Latency** | **$86.0\text{ ms}$** | $< 250\text{ ms}$ | ✅ PASSED |
| **Software Test Suite** | **$272 / 272\text{ (100\%)}$** | $100\%$ | ✅ PASSED |

---

## 📜 Documentation Index

- 📄 [`docs/research.md`](docs/research.md) — **IEEE Format Scientific Research Paper**: Architecture, Formulations & Empirical Validation
- 📘 [`docs/architecture.md`](docs/architecture.md) — System Architecture, Data Flow & Component Schemas
- 🎨 [`docs/design.md`](docs/design.md) — Bio-Sentinel Design System, Tokens, Pydeck Map & CSS Styles
- 📋 [`docs/prd.md`](docs/prd.md) — Product Requirements, Threat Hierarchy & Non-Functional Specifications
- 📊 [`docs/results.md`](docs/results.md) — Acoustic Distance Propagation & Noise Robustness Experiments
- 🧠 [`docs/memory.md`](docs/memory.md) — Engineering Milestones, Architectural Decisions & Roadmaps
- ⚡ [`hardware/README.md`](hardware/README.md) — Hardware Abstraction Layer, Dummy Simulators & ESP32-S3 Integration
- 🧠 [`inference/README.md`](inference/README.md) — Acoustic Preprocessing, Model Loader & Inference Pipeline
- 🚀 [`DEPLOYMENT.md`](DEPLOYMENT.md) — Cloud & Production Deployment Reference Guide

---

<div align="center">
  <sub>AuraForest Sentinel · Ministry of Environment, Forest and Climate Change · Developed by Mithul Kannan</sub>
</div>