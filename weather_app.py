import requests
import json
from config import API_KEY # ดึง Key มาจากไฟล์ config.py อย่างปลอดภัย

# กำหนดค่า API
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

# ฟังก์ชันหลักสำหรับตรวจสอบสภาพอากาศ
def get_weather(city_name):
    params = {
        'q': city_name,
        'appid': API_KEY,
        'units': 'metric', 
        'lang': 'th' # ขอให้แสดงผลเป็นภาษาไทย
    }

    try:
        # ส่งคำขอ HTTP ไปยัง API
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status() # ตรวจสอบสถานะว่าสำเร็จหรือไม่

        weather_data = response.json() 

        # ตรวจสอบว่ามีการดึงข้อมูลสภาพอากาศมาจริงหรือไม่
        if 'main' not in weather_data:
            print("⚠️ ข้อมูลสภาพอากาศไม่สมบูรณ์ โปรดตรวจสอบชื่อเมือง")
            return

        # การเข้าถึงข้อมูลใน Dictionary (JSON)
        main = weather_data['main']
        weather_desc = weather_data['weather'][0]['description']

        # แสดงผลลัพธ์
        print("\n=== สภาพอากาศปัจจุบัน ===")
        print(f"เมือง: {weather_data['name']}")
        print(f"อุณหภูมิ: {main['temp']:.1f}°C")
        print(f"อุณหภูมิสูงสุด: {main['temp_max']:.1f}°C")
        print(f"อุณหภูมิต่ำสุด: {main['temp_min']:.1f}°C")
        print(f"ความชื้น: {main['humidity']}%")
        print(f"ลักษณะอากาศ: {weather_desc.capitalize()}")
        print("==========================")

    except requests.exceptions.HTTPError as e:
        # 404 Client Error: Not Found
        if response.status_code == 404:
            print(f"⚠️ ไม่พบเมือง '{city_name}' โปรดตรวจสอบการสะกด")
        # 401 Client Error: Unauthorized (มักเกิดจาก API Key ไม่ถูกต้องหรือยังไม่เปิดใช้งาน)
        elif response.status_code == 401:
            print("⚠️ API Key ไม่ถูกต้อง หรือยังไม่พร้อมใช้งาน (รหัส 401)")
        else:
            print(f"⚠️ เกิดข้อผิดพลาด HTTP: {e}")
            
    except requests.exceptions.ConnectionError:
        print("⚠️ เกิดข้อผิดพลาดในการเชื่อมต่ออินเทอร์เน็ต")
        
    except Exception as e:
        print(f"⚠️ เกิดข้อผิดพลาดที่ไม่คาดคิด: {e}")

# จุดเริ่มต้นการทำงานของโปรแกรม
if __name__ == "__main__":
    print("ยินดีต้อนรับสู่โปรแกรมตรวจสอบสภาพอากาศ")
    city = input("กรุณาป้อนชื่อเมือง (ภาษาอังกฤษ): ")
    get_weather(city)