import asyncio
import time


async def compress_file(filename):
    print(f"Compressing {filename}...")
    await asyncio.sleep(2)
    print(f"{filename} compressed!")


async def main():
    files = ["file1.zip", "file2.zip", "file3.zip", "file4.zip", "file5.zip"]

    start_time = time.time()

    tasks = [compress_file(file) for file in files]
    await asyncio.gather(*tasks)

    end_time = time.time()

    print("\nAll files compressed!")
    print("Execution time:", end_time - start_time)


if __name__ == "__main__":
    asyncio.run(main())
