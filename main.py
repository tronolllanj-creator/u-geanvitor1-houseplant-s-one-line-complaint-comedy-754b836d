# Grader entrypoint: writes single line to output path

# Literal constant: exact text required by spec
LINE = "You watered the plastic succulent. I watched. Withered leaves don't blink, remember?"

# Import filesystem and environment variables via standard library
import os

# Resolve output directory from env variable, defaulting to /output
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Create the output directory if it does not exist
os.makedirs(output_dir, exist_ok=True)

# Primary entry file location
primary_path = os.path.join(os.sep.join([output_dir, "entry.txt"]))

# Build the final content string: line plus a single trailing newline
content = LINE + "\n"

# Validate length and ensure it is not only whitespace
if not (1 <= len(content) <= 160 and content.strip()):
    raise ValueError("content failed length or whitespace validation")

# Write the UTF-8 encoded content to the primary entry file
with open(primary_path, "w", encoding="utf-8") as f:
    f.write(content)

# Optional: best-effort mirror write to /output if using a custom directory
# Silently ignore errors for this secondary path
if os.path.abspath(output_dir) != os.path.abspath("/output"):
    try:
        os.makedirs("/output", exist_ok=True)
        mirror_path = "/output/entry.txt"
        with open(mirror_path, "w", encoding="utf-8") as f:
            f.write(content)
    except Exception:
        pass  # Ignore secondary write failures

# Print the final resolved path and the character count of the generated string
print(primary_path, len(content))
