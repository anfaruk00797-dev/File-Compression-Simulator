# File Compression Simulator (Thread, Asyncio, Process Pool)
คำอธิบายโครงงาน

งานนี้จัfเพื่อทดลองและทำความเข้าใจการทำงานของการประมวลผลแบบทำงานพร้อมกัน (Concurrency) ในภาษา Python โดยเปรียบเทียบ 3 วิธี ได้แก่

-Thread

-Asyncio

-Process Pool

โปรแกรมจำลองการบีบอัดไฟล์จำนวน 5 ไฟล์ โดยกำหนดให้แต่ละไฟล์ใช้เวลา 2 วินาที (จำลองเวลาในการทำงาน)

โครงสร้างไฟล์

ในโปรเจกต์ประกอบด้วยไฟล์ดังนี้

sequential_compression.py

thread_compression.py

asyncio_compression.py

process_pool_compression.py

แต่ละไฟล์เป็นการทดลองคนละรูปแบบ

1) Sequential Version

ทำงานแบบปกติ คือประมวลผลทีละไฟล์ตามลำดับ

เวลาที่ใช้ประมาณ 10 วินาที
(5 ไฟล์ × 2 วินาที)

2) Thread Version

ใช้ threading.Thread

สามารถทำงานหลายไฟล์พร้อมกันได้

เวลาที่ใช้ประมาณ 2 วินาที

เหมาะกับงานที่รอ I/O เช่น อ่านไฟล์ หรือรอข้อมูลจากเครือข่าย

3) Asyncio Version

ใช้ async และ await

จัดการงานหลายงานผ่าน event loop

เวลาที่ใช้ประมาณ 2 วินาที

เหมาะกับงานที่เป็น asynchronous เช่น งานที่ต้องรอการตอบกลับ

4) Process Pool Version

ใช้ concurrent.futures.ProcessPoolExecutor

แยกการทำงานเป็นหลาย Process

เวลาที่ใช้ประมาณ 2 วินาที

เหมาะกับงานที่ใช้ CPU หนัก ๆ เพราะสามารถใช้หลาย core ได้

วิธีรันโปรแกรม

Sequential:
python sequential_compression.py

Thread:
python thread_compression.py

Asyncio:
python asyncio_compression.py

Process Pool:
python process_pool_compression.py

# สิ่งที่ได้เรียนรู้

เข้าใจความแตกต่างของ Thread, Asyncio และ Process Pool

เห็นผลของการทำงานแบบพร้อมกันต่อเวลาในการประมวลผล

รู้ว่าแต่ละวิธีเหมาะกับงานประเภทใด