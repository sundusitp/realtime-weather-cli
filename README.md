# ☁️ Simple Python Weather Checker (CLI)

[![Python 3.x](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![API](https://img.shields.io/badge/API-OpenWeatherMap-orange.svg)](https://openweathermap.org/)

โปรเจกต์สำหรับผู้เริ่มต้นที่พัฒนาด้วย **Python** โดยใช้ความสามารถในการสื่อสารกับ External API เพื่อดึงข้อมูลสภาพอากาศแบบเรียลไทม์ผ่าน Command Line Interface (CLI).

---

## ✨ คุณสมบัติหลัก (Features)

* **Real-time Data:** ดึงข้อมูลสภาพอากาศปัจจุบันจาก OpenWeatherMap API
* **Simple Interface:** รับชื่อเมืองจากผู้ใช้และแสดงผลลัพธ์ที่กระชับ
* **Secure API Key:** ใช้ไฟล์ `.gitignore` เพื่อซ่อน API Key ไม่ให้เผยแพร่ต่อสาธารณะ
* **Error Handling:** จัดการข้อผิดพลาดเมื่อเมืองที่ป้อนไม่ถูกต้อง หรือเกิดปัญหาการเชื่อมต่อ API

## 🛠️ การติดตั้งและการใช้งาน (Setup & Usage)

### 1. Requirements

* Python 3.x ติดตั้งบนเครื่องของคุณ
* API Key จาก OpenWeatherMap

### 2. ติดตั้ง Dependencies

โปรเจกต์นี้ต้องการไลบรารีภายนอกชื่อ `requests`:

```bash
pip install requests
