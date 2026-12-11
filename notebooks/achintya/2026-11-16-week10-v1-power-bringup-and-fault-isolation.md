# Week 10 — v1 Power Bring-Up Failure & Protection-Stage Fault Isolation

**Dates:** 2026-11-16 to 2026-11-22  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** First Powered Bring-Up Attempt on `V0.1.0b` & U5 Fault Localization (`2026-11-20`)

---

## 1. Weekly Objectives

1. Perform staged power-on testing of the assembled `v0.1.0b` custom mainboard (`Team 17 V0.1.0b 20260929`) with all peripheral branches disabled.
2. Diagnose any missing rail voltages, enumeration failures, or soldering/continuity issues before attempting SWD flashing or motor/NFC operation.
3. Coordinate with the TA on fine-probe inspection and repair of any localized SMD solder faults.

---

## 2. Session Logs & Record of Work

### 2026-11-16 – 2026-11-19 — Single-Module Mechanical Trial Prep & Bring-Up Readiness

* **Objectives:** Finalize pre-power visual checks on `v0.1.0b` and prepare a single-module mechanical assembly for upcoming loaded tests.
* **Record of Work:**
  * Supported pre-power inspection of the soldered `v0.1.0b` board and verified our bench test procedure (checking `TP1` `VBUS_RAW`, `TP3` `3V3_LOGIC`, and `5V_PROTECTED` with `MOTOR_EN` and `NFC_EN` off before connecting loads).
  * Separately, Ziyan packaged an isolated single-module `R32-F01` validation print (`Nov 19`, retaining the original `35 mm` leaf width from `#69603`) so single-slot mechanical motion can be tested independently of the full 3-slot housing.

---

### 2026-11-20 (Friday) — First Powered Check on `V0.1.0b` & `U5` (`TPS259630`) Fault Isolation

* **Objectives:** Energize the `v0.1.0b` mainboard via USB-C with no loads attached, verify the $5\text{ V}$ and $3.3\text{ V}$ rails, and confirm `SWD` / USB visibility.
* **Observed Problem & Team Bench Measurements (`Keysight 34461A`):**
  * During team bench testing with the TA workflow (`Nov 20`), connecting USB-C produced **no USB enumeration, no DFU/serial port, and `D2` (`3V3_LOGIC` LED) stayed OFF** while `D1` (`VBUS_RAW`) lit normally.
  * Multimeter measurements relative to `TP2`/`TP4` (`GND`) localized the voltage drop across the `U5` (`TPS259630DDAR`) eFuse stage (`Table 1`).

#### Table 1 — `V0.1.0b` Initial Power Bring-Up Readings (`2026-11-20`, Loads Disabled)

| Test Node / Measurement | Expected | Measured Result | Interpretation |
| :--- | :---: | :---: | :--- |
| **`TP1` (`VBUS_RAW` to `TP2`)** | $4.75\text{–}5.25\text{ V}$ | **$5.25883\text{ V}$** | Healthy USB-C $5\text{ V}$ input (`D1` ON) |
| **`R35` Left (`VBUS_IDEAL` to `TP4`)** | $\sim 5.0\text{ V}$ | **$4.8\text{ V}$** | Power reaches pre-eFuse side across `Q1` |
| **`R35` Right (`EN/UVLO`) / `R37` Right (`OVLO`)** | $>1.2\text{ V}$ / $<1.2\text{ V}$ | **$1.376\text{ V}$ / $1.01\text{ V}$** | Static divider thresholds valid |
| **`C18` Left / `C19` Lower (`5V_PROTECTED`)** | $\sim 5.0\text{ V}$ | **$74.7\text{ mV}$ / $74.4\text{ mV}$** | Protected $5\text{ V}$ rail missing downstream of `U5` |
| **`TP3` (`3V3_LOGIC` to `TP4`)** | $3.14\text{–}3.47\text{ V}$ | **$0.227\text{ V}$** | `LDL1117S33R` unpowered (`D2` OFF) |
| **Unpowered `TP3–TP4` / `C19–TP4` Resistance** | High-Z (no short) | **$106.39\text{ k}\Omega$ / $70\text{–}90\text{ k}\Omega$** | Rules out a downstream hard short to `GND` |
| **Unpowered `R39` Upper / Lower to `TP4`** | $0\,\Omega$ / $464\,\Omega$ | **$0.6\,\Omega$ / $464\,\Omega$** | `ILM` resistor nominal |
| **Unpowered `U5` Upper-Left Lead to `TP4`** | $\sim 0.3\,\Omega$ (GND) | **$38.8\text{ k}\Omega$** | High-resistance/open ground path on `U5` pin 1 |

* **Diagnosis & TA Handoff:**
  * Because unpowered resistance checks ruled out hard shorts on both `5V_PROTECTED` and `3V3_LOGIC` while `C18`/`C19` sat at $\sim 75\text{ mV}$ despite valid `VBUS_IDEAL` and `EN/UVLO`/`OVLO` thresholds, the fault isolated to the **`U5` (`TPS259630`) protection stage**—specifically the **$38.8\text{ k}\Omega$ reading on `U5`'s upper-left (`GND`) lead**.
  * Left power disconnected and handed the board to the TA for magnified inspection and fine-probe reflow/rework on `U5` before attempting SWD flashing or peripheral tests.

---

## 3. Next Steps (Week 11)

1. Coordinate with the TA on inspecting and repairing the `U5` (`TPS259630`) upper-left ground solder joint to restore `5V_PROTECTED` and `3V3_LOGIC`.
2. Continue refining a lean, fail-safe bring-up firmware image (`v1_bringup`) with strict safety interlocks, crystal-less USB clocking, and per-stage diagnostics so we can flash and test the mainboard immediately once the power rail is restored.

---

## 4. References

1. Texas Instruments, *"TPS2596xx 2.7-V to 19-V, 0.13-A to 2-A eFuse with Integrated FET,"* Data Sheet SLVSEZ6A, June 2020.
2. Team 17, *"V1 Power Bring-Up: Low 3.3 V Rail (`2026-11-20`),"* `outputs/v1-bringup-mac-2026-11-20/` & `notebooks/tom/sources/semester-2026/session-2026-11-20-v1-power-bringup.md.txt`.
