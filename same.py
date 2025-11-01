def read_in_chunk (file_name, chunk_size = 8):
    with open(file_name,"r",encoding="utf-16") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            yield chunk

file_p = "messages.txt"

print(f"Reading data from {file_p}")
print("=====================================")

for chunk in read_in_chunk(file_p,8):
    print("read:",chunk)