# Low-Level Design (LLD): Enterprise Energy Infrastructure Management System

**Project Title:** Natural Language Interface for Energy Grid Operations (Grid OS Pro)  
**Academic Identifier:** 23BCAICD049 (Primary Author)  
**Course:** BCA in Artificial Intelligence & Cloud Computing  
**Version:** 3.1.0 (Extended Production Blueprint)
**Date:** April 29, 2026

---

## Table of Contents
1. [Introduction](#1-introduction)
   - 1.1 Purpose of the Document
   - 1.2 System Scope
   - 1.3 Target Audience
   - 1.4 Definitions and Acronyms
2. [Project Goal and Strategic Objectives](#2-project-goal)
   - 2.1 Problem Statement
   - 2.2 Operational Goals
3. [Component Level Design](#3-component-design)
   - 3.1 Simulator Engine (`grid_simulator.py`)
   - 3.2 Backend API (`app.py`)
   - 3.3 Database Layer (`database.py`)
   - 3.4 Presentation Layer (`index.html`)
4. [Algorithmic Architecture](#4-algorithmic-architecture)
   - 4.1 Heuristic NLI Routing Algorithm
   - 4.2 Physics-Based Load Simulation Model
   - 4.3 Predictive Load Forecasting Logic
5. [Process and Sequence Flows](#5-flows)
   - 5.1 Telemetry Sync Flow
   - 5.2 Command Execution Sequence
6. [Data Design and Schema](#6-data-design)
   - 6.1 Database Entity Relationship
   - 6.2 JSON Telemetry Structure
   - 6.3 State Mutation Rules
7. [User Interface (UI) Components](#7-ui-components)
   - 7.1 Sidebar Navigation and Metrics
   - 7.2 Interactive SVG Topology Map
   - 7.3 Real-time Consumption Chart
8. [Error Handling and Resilience](#8-error-handling)
9. [Challenges and Mitigation](#9-challenges)
10. [Future Scalability](#10-future)
11. [References](#11-references)

---

## 1. Introduction

### 1.1 Purpose of the Document
This Low-Level Design (LLD) document provides an exhaustive technical specification for the **Enterprise Energy Infrastructure Management System**. It translates high-level functional requirements into a granular architectural blueprint, detailing class structures, algorithmic logic, and data-flow patterns. This document is the primary technical asset for project **23BCAICD049**.

### 1.2 System Scope
The scope encompasses a full-stack operational environment:
- A high-fidelity physics-based grid simulator.
- A local heuristic Natural Language Interface (NLI) for command processing.
- A real-time monitoring dashboard with glassmorphic aesthetics.
- A persistent audit trail using SQLite.

### 1.3 Definitions and Acronyms
- **NLI**: Natural Language Interface.
- **SRE**: Site Reliability Engineer.
- **MTTR**: Mean Time to Resolution.
- **AJAX**: Asynchronous JavaScript and XML.
- **SVG**: Scalable Vector Graphics.

---

## 2. Project Goal and Strategic Objectives

### 2.1 Problem Statement
In traditional energy management, operators are overwhelmed by complex tables and static GUIs. During grid stress (overload or storms), finding the right controls leads to delays in critical decision-making.

### 2.2 Operational Goals
1. **Speed of Action:** Enable commands like "status of S1" to be processed in <10ms.
2. **Visual Clarity:** Use color-coded SVG mapping to identify faults instantly.
3. **Predictive Safety:** Anticipate overloads before they occur via a 30-minute look-ahead model.

---

## 3. Component Level Design

### 3.1 Simulator Engine (`grid_simulator.py`)
The "Heart" of the system, responsible for all state changes.
- **State Object:** Stores a dictionary of 5 sectors with status, load, and priority.
- **`update_simulation()`**: Advances simulated time and recalculates physics.
- **`process_nlp_command()`**: The NLI entry point that parses strings and returns actionable responses.

### 3.2 Backend API (`app.py`)
The "Nervous System" that bridges logic and UI.
- **Endpoint `/api/metrics`**: Streams live telemetry.
- **Endpoint `/get_response`**: Receives user chat input and routes it to the simulator.

### 3.3 Database Layer (`database.py`)
The "Memory" of the system.
- **`log_incident()`**: Standardized SQL insert for every grid fault.
- **`log_telemetry()`**: Periodic logging for historical analysis.

---

## 4. Algorithmic Architecture

### 4.1 Heuristic NLI Routing Algorithm
The NLI uses a prioritized keyword-extraction pipeline:
1. **Pre-processing:** Lowercase -> Strip Special Characters -> Tokenize.
2. **Entity Detection:** Scans for "Sector X" using Regex `(sector\s\d)`.
3. **Intent Scoring:**
   - If "status" exists -> Type = QUERY.
   - If "down/outage" exists -> Type = FAULT_TRIGGER.
   - If "restore/fix" exists -> Type = RECOVERY.

### 4.2 Physics-Based Load Simulation Model
Load ($L$) for any sector is calculated as:
$$L = Base + (Amp \times \sin(\pi \times \frac{t-6}{12})) + W_{adj} + Noise$$
- $t$: Current simulation hour.
- $W_{adj}$: Adjustment based on weather (e.g., +20% for Heatwaves).

---

## 5. Process and Sequence Flows

### 5.1 Telemetry Sync Flow
1. **Frontend**: `setInterval` triggers every 3s.
2. **Frontend**: Calls `fetch('/api/metrics')`.
3. **Backend**: Triggers `simulator.update_simulation()`.
4. **Backend**: Returns updated JSON metrics.
5. **Frontend**: Updates sidebar values, Chart.js datasets, and SVG map colors.

### 5.2 Command Execution Sequence
1. **User**: Types "Log an outage for Sector 2".
2. **Frontend**: Sends POST request with the message.
3. **Simulator**: Normalizes string to "log outage sector 2".
4. **Simulator**: Identifies "Sector 2" and "outage".
5. **Simulator**: Updates internal state of S2 to "Offline".
6. **Database**: Records incident: `INSERT INTO incidents...`.
7. **Simulator**: Returns HTML string: "Disabling power to <b>Sector 2</b>."

---

## 6. Data Design and Schema

### 6.1 Database Entity Relationship
**Table: `incidents`**
| Field | Type | Constraint |
|-------|------|------------|
| id | INTEGER | Primary Key, Auto-increment |
| timestamp | DATETIME | DEFAULT CURRENT_TIMESTAMP |
| sector | TEXT | NOT NULL |
| event_type | TEXT | "Outage", "Restoration", etc. |
| description | TEXT | Detailed log message |

### 6.2 JSON Telemetry Structure
```json
{
  "status": "Stable",
  "active_load": 74.5,
  "forecast_load": 78.2,
  "sim_time": "14:00",
  "weather": "Clear"
}
```

---

## 7. User Interface (UI) Components

### 7.1 Sidebar Navigation and Metrics
- **Grid Health Box:** Dynamic border color (Green/Red).
- **Live Telemetry:** Digital readouts for Load % and Renewables %.

### 7.2 Interactive SVG Topology Map
- **SVG Paths:** 5 distinct paths representing geographical zones.
- **Event Handlers:** Each path has an `onclick` that sends a "status" command for that sector.

### 7.3 Real-time Consumption Chart
- **Library:** Chart.js.
- **Dual Lines:** A solid line for real-time and a dashed line for predicted load.

---

## 8. Error Handling and Resilience
- **Input Sanitization:** Prevents crashes from malformed NLI commands.
- **Connection Checks:** The chat terminal displays a warning if the backend server is unreachable.
- **State Validation:** The simulator refuses to "restore" a sector that is already online.

---

## 9. Challenges and Mitigation
- **NLP Ambiguity:** Mitigated by using strict bounding regex.
- **UI Performance:** Mitigated by using `update('none')` in Chart.js to reduce re-rendering.

---

## 10. Future Scalability
1. **Multi-Region Support:** Scaling the simulator to handle 100+ sectors.
2. **AI fallback:** Integrating a local LLM for queries not caught by heuristics.

---

## 11. References
1. Python Official Documentation (v3.12).
2. Flask RESTful API Patterns.
3. IEEE Smart Grid Telemetry Standards.
4. Capstone Portfolio ID: **23BCAICD049**.

---
**[END OF EXTENDED LLD SPECIFICATION]**
