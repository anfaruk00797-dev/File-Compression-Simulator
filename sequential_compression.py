import time


# ฟังก์ชันจำลองการบีบอัดไฟล์
def compress_file(filename):
    print(f"Compressing {filename}...")
    time.sleep(2)  # จำลองว่าใช้เวลา 2 วินาที
    print(f"{filename} compressed!")


def main():
    files = ["file1.zip", "file2.zip", "file3.zip", "file4.zip", "file5.zip"]

    start_time = time.time()

    for file in files:
        compress_file(file)

    end_time = time.time()

    print("\nAll files compressed!")
    print("Execution time:", end_time - start_time)


if __name__ == "__main__":
    main()
