<div align="center">

<!-- Header Banner -->
<h1>🏛️ CitizenAI</h1>
<h3>AI-Powered Public Complaint & Auto-Resolution System</h3>

<p>
  <strong>Transforming civic grievance management with intelligent intake, real-time tracking, and a sleek dark-mode command center.</strong>
</p>

<p>
  <a href="https://github.com/<your-username>/AI-public-complaint-system">
    <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  </a>
  <a href="https://streamlit.io/">
    <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  </a>
  <a href="https://pandas.pydata.org/">
    <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  </a>
  <a href="https://www.sqlite.org/">
    <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge" alt="License" />
  </a>
</p>

<p>
  <a href="#-live-demo">Live Demo</a> •
  <a href="#-key-features">Features</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-roadmap">Roadmap</a>
</p>

</div>

---

## 📌 Overview

Public grievance portals are often slow, fragmented, and difficult to navigate—leaving citizens in the dark and officials overwhelmed by unstructured complaints. **CitizenAI** reimagines civic complaint management as a unified, high-efficiency platform built on Python and Streamlit.

Designed with a **GitHub-inspired dark-mode executive UI**, it streamlines the entire lifecycle of a complaint: from structured intake and automated processing to persistent storage, real-time status monitoring, and administrative management.

---

## ✨ Key Features

<table>
  <tr>
    <td width="50%">
      <h3>⚡ Automated Complaint Pipeline</h3>
      Dedicated processing engine (<code>processor.py</code>) handles incoming complaints cleanly, enabling rapid retrieval and structured workflow management.
    </td>
    <td width="50%">
      <h3>🎨 Executive Dark-Mode UI</h3>
      Custom-engineered CSS theme in Streamlit featuring sharp card layouts (<code>#161b22</code>), crisp borders (<code>#30363d</code>), wide-screen responsiveness, and metric callouts.
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>🗄️ Persistent Data Layer</h3>
      Built-in database initialization, structured storage, and clean deletion workflows managed securely via <code>database.py</code>.
    </td>
    <td width="50%">
      <h3>📊 Data-Driven Dashboard</h3>
      Integrates <strong>Pandas</strong> for fast tabular manipulation, clean record presentation, and instant visibility into complaint metrics.
    </td>
  </tr>
</table>

---

## 🏗️ Architecture

```text
┌──────────────────────┐      ┌──────────────────────────┐      ┌───────────────────────┐
│   Citizen / Admin    │      │   Processing Engine      │      │   Persistent Storage  │
│      (main.py)       │ ───▶ │     (processor.py)       │ ───▶ │     (database.py)     │
│                      │      │                          │      │                       │
│ • Streamlit Wide UI  │ ◀─── │ • process_complaint()    │ ◀─── │ • init_db()           │
│ • Custom Dark CSS    │      │ • get_all_complaints()   │      │ • delete_complaint()  │
│ • Metric Dashboards  │      │ • Pandas Structuring     │      │ • CRUD Operations     │
└──────────────────────┘      └──────────────────────────┘      └───────────────────────┘
