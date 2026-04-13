# ⚡ Advanced micro:bit Power Monitor

This project turns your micro:bit and Forward Education kit into a professional-grade electrical monitoring tool. It implements data smoothing, peak memory, and a safety alarm system for robust energy analysis.

## 🚀 Key Improvements
* **Moving Average Filter:** Smooths out noisy electrical readings by averaging the last 5 samples.
* **Over-Current Alarm:** Built-in safety logic that triggers a visual 'X' and an audible alert if current exceeds `800mA`.
* **Four-Mode Display System:** Cycle through different data visualizations using the micro:bit buttons.
* **Peak Memory:** Automatically records and stores the highest current spike detected during operation.

## 🕹 Controls

| Input | Function | Result |
| :--- | :--- | :--- |
| **Button A** | Change Operation Mode | Cycles 0-3 (Mode ID shown briefly) |
| **Button B** | Reset Peak Memory | Clears the "Highest Recorded" value |
| **P0 Pin** | Analog Monitoring | Feeds raw data for Diagnostic Mode |
| **I/V Sensor**| Current Monitoring | Powers the graph and average modes |

## 🛠 Operation Modes

1. **Mode 0: Live Bar Graph** - Real-time visual scale of current flow (0-1000mA).
2. **Mode 1: Peak Memory** - Displays the highest current value recorded since the last reset.
3. **Mode 2: Raw Analog** - Shows direct sensor voltage values (0-1023) for troubleshooting.
4. **Mode 3: Smoothed Average** - Displays current flow after passing through a 5-point moving average filter.

## ⚙️ Setup & Installation

1. Open [MakeCode for micro:bit](https://makecode.microbit.org/).
2. Click on **Extensions** and search for `fwd-edu`.
3. Switch to the **Python** editor and paste the enhanced script.
4. Flash the `.hex` file to your micro:bit.

## 📋 Hardware Requirements

* [micro:bit V2](https://microbit.org/)
* [Forward Education Breakout Board](https://forwardedu.com/)
* Forward Education Voltage/Current Sensor
* (Optional) Buzzer/Speaker for the alarm

---
*Developed for advanced energy monitoring and safety testing.*
