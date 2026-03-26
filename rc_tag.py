import sys
import subprocess
import re

# Run git command
def run_cmd(command):
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        print("Error:", result.stderr)
        sys.exit(1)
    return result.stdout.strip()


# Get all RC tags
def get_rc_tags():
    tags = run_cmd(["git", "tag"]).split("\n")
    rc_tags = []

    for tag in tags:
        if tag.startswith("rc/"):
            rc_tags.append(tag)

    return rc_tags


# Get latest version and increment Y
def get_next_version(rc_tags):
    if not rc_tags:
        return "1.0.0"

    versions = []

    for tag in rc_tags:
        nums = re.findall(r'\d+', tag)
        versions.append(list(map(int, nums)))

    versions.sort()
    x, y, z = versions[-1]

    y += 1   # increment minor version

    return f"{x}.{y}.{z}"


# Create and push tag
def create_tag(tag):
    run_cmd(["git", "tag", tag])
    run_cmd(["git", "push", "origin", tag])


if __name__ == "__main__":

    create_release = False

    # Check flag
    if len(sys.argv) > 1 and sys.argv[1] == "--create-release":
        create_release = True

    # Step 1: get existing RC tags
    rc_tags = get_rc_tags()

    # Step 2: calculate next version
    new_version = get_next_version(rc_tags)

    rc_tag = f"rc/{new_version}"

    # Step 3: create RC tag
    print("Creating RC tag:", rc_tag)
    create_tag(rc_tag)

    # Step 4: create release tag if flag given
    if create_release:
        print("Creating Release tag:", new_version)
        create_tag(new_version)