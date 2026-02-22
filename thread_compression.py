import time
import threading


def compress_file(filename):
    print(f"Compressing {filename}...")
    time.sleep(2)
    print(f"{filename} compressed!")


def main():
    files = ["file1.zip", "file2.zip", "file3.zip", "file4.zip", "file5.zip"]

    threads = []
    start_time = time.time()

    for file in files:
        thread = threading.Thread(target=compress_file, args=(file,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.time()

    print("\nAll files compressed!")
    print("Execution time:", end_time - start_time)


if __name__ == "__main__":
    main()
