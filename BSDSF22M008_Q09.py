
import threading
import yaml
import os

def read_yaml(file_path, shared_data, lock):
    with open(file_path, "r") as f:
        data = yaml.safe_load(f)
    with lock:  
        shared_data[os.path.basename(file_path)] = data
    print(f"Thread finished reading: {file_path}")

if __name__ == "__main__":
    directory = "yaml_files"  
    os.makedirs(directory, exist_ok=True)

   
    for i in range(3):
        sample_path = os.path.join(directory, f"file{i+1}.yaml")
        with open(sample_path, "w") as f:
            yaml.dump({"id": i+1, "name": f"Sample {i+1}"}, f)

    shared_data = {}
    lock = threading.Lock()
    threads = []

    for filename in os.listdir(directory):
        if filename.endswith(".yaml"):
            path = os.path.join(directory, filename)
            t = threading.Thread(target=read_yaml, args=(path, shared_data, lock))
            t.start()
            threads.append(t)

    for t in threads:
        t.join()

    print("\nFinal Parsed Data:")
    for fname, content in shared_data.items():
        print(f"{fname}: {content}")
