import os

# Define the base directory
base_dir = "test_env"

# Create directories
# exist_ok=True, prevents errors if the directory already exists
os.makedirs(os.path.join(base_dir, "config"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "data"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "logs"), exist_ok=True)

# Create some files
files_to_create = {
      "app.py": "# Main application code",
      "README.md": "# Project Documentation",
      "config/settings.conf": "host=localhost\nport=8080",
      "config/database.conf": "db_name=test_db",
      "logs/errors.log": "Error: connection failed"
}

for path, content in files_to_create.items():
    full_path = os.path.join(base_dir, path)
    with open(full_path, 'w') as f:
         f.write(content)
    print(f"Created: {full_path}")
