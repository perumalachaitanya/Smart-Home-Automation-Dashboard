# 🏠 Smart Home Automation Dashboard

A Streamlit-based Smart Home Automation Dashboard that simulates real-time home automation using virtual sensors and intelligent control logic.

---

## 📌 Project Overview

This project demonstrates how a smart home system can automatically control appliances based on environmental conditions and user inputs.
The dashboard simulates:

- Motion Detection
- Light Detection
- Temperature Monitoring
- Door Status Monitoring
- Security System
- Energy Saving Mode
- Manual Appliance Control

---

## 🚀 Features

### Smart Lighting

Automatically turns ON lights when:

- Motion is detected
- Environment is dark

### Smart Fan Control

Automatically turns ON fan when:

- Temperature exceeds 30°C

### Smart AC Control

Automatically turns ON AC when:

- Temperature exceeds 35°C

### Security Alarm

Triggers alarm when:

- Security Mode is enabled
- Door is opened

### Energy Saving Mode

Activates when:

- No motion is detected

### Manual Override

Allows users to manually control:

- Light
- Fan
- AC

---

## 🛠 Tech Stack

- Python
- Streamlit
- Pandas

---

## 🏗 Project Structure

Smart-Home-Automation-Dashboard/

├── app.py

├── requirements.txt

├── README.md

├── images/

│ ├── dashboard.png

│ ├── automation.png

│ └── outputs.png

└── .gitignore

---

## ⚙️ Installation

Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Smart-Home-Automation-Dashboard.git
```

Move Into Folder

```bash
cd Smart-Home-Automation-Dashboard
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run Application

```bash
streamlit run app.py
```

---

## 📋 Automation Rules

| Condition | Action |
|------------|---------|
| Motion + Low Light | Light ON |
| Temperature > 30°C | Fan ON |
| Temperature > 35°C | AC ON |
| Security Mode + Door Open | Alarm ON |
| No Motion | Energy Saving Mode |

---

## 📷 Project Screenshots

![Dashboard](images/a1.png)
![Dashboard](images/a2.png)
![Dashboard](images/a3.png)
![Dashboard](images/a4.png)
![Dashboard](images/a5.png)
![Dashboard](images/a6.png)

---

## 🎯 Learning Outcomes

- Smart Home Automation Concepts
- Sensor-Based Decision Making
- Real-Time Monitoring
- Streamlit Development
- Interactive Dashboard Design
- Industry-Oriented Project Development

---

## 🔮 Future Enhancements

- MQTT Integration
- ESP32 Connectivity
- Home Assistant Integration
- Mobile App Control
- AI-Based Automation
- Voice Assistant Support

---

## 💡 Use Cases

- Smart Homes
- Building Automation
- IoT Projects
- Academic Demonstrations
- Automation Research
- Dashboard Development Practice

---

## 👨‍💻 Author
P.S.Chaitanya Sree

---

## ⭐ If you found this project useful

Give the repository a Star ⭐ on GitHub.