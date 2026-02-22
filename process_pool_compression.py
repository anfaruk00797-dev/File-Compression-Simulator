import time
from concurrent.futures import ProcessPoolExecutor


def compress_file(filename):
    print(f"Compressing {filename}...")
    time.sleep(2)
    print(f"{filename} compressed!")
    return filename


def main():
    files = ["file1.zip", "file2.zip", "file3.zip", "file4.zip", "file5.zip"]

    start_time = time.time()

    with ProcessPoolExecutor() as executor:
        executor.map(compress_file, files)

    end_time = time.time()

    print("\nAll files compressed!")
    print("Execution time:", end_time - start_time)


if __name__ == "__main__":
    main()
