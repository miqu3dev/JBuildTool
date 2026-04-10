import argparse
import json
import sys
import subprocess

# ARGUMENTS #
parser = argparse.ArgumentParser(description="A simple build and execution manager for Java :D")
parser.add_argument("-c", "--compile", action="store_true")
parser.add_argument("-x", "--execute", action="store_true")
parser.add_argument("-v", "--verbose", action="store_true")
parser.add_argument("-f", "--file", type=str)
args = parser.parse_args()


def use_dependencies(dependencies, command):
    if dependencies["module-path-entry"]["enable"]:
        command = add_module_path_entry(dependencies["module-path-entry"], command)
    if dependencies["class-path-entry"]["enable"]:
        command = add_class_path_entry(dependencies["class-path-entry"], command)
    return command


def add_class_path_entry(class_path_entry, command):
    # -cp
    if len(class_path_entry["path"]) != 0:
        command += " -cp "

        if len(class_path_entry["path"]) > 1:
            for i in class_path_entry["path"]:
                command += i

                if i == class_path_entry["path"][len(class_path_entry["path"]) - 1]:
                    continue

                command += ":"
        else:
            command += class_path_entry["path"][0]
    else:
        print("\033[31m[ERROR]\033[0m Invalid value for 'path' in JSON file: expected a non-empty list")
        sys.exit(1)

    return command

def add_module_path_entry(module_path_entry, command):

    # --module-path
    if len(module_path_entry["path"]) != 0:
        command += " --module-path "

        if len(module_path_entry["path"]) > 1:
            for i in module_path_entry["path"]:
                command += i

                # avoid trailing ':'
                if i == module_path_entry["path"][len(module_path_entry["path"]) - 1]:
                    continue

                command += ":"
        else:
            command += module_path_entry["path"][0]
    else:
        print("\033[31m[ERROR]\033[0m Invalid value for 'path' in JSON file: expected a non-empty list")
        sys.exit(1)

    # --add-modules
    if len(module_path_entry["add-modules"]) != 0:
        command += " --add-modules "

        if len(module_path_entry["add-modules"]) > 1:
            for i in module_path_entry["add-modules"]:
                command += i

                if i == module_path_entry["add-modules"][len(module_path_entry["add-modules"]) - 1]:
                    continue

                command += ","
        else:
            command += module_path_entry["add-modules"][0]
    else:
        print("\033[31m[ERROR]\033[0m Invalid value for 'add-modules' in JSON file' in JSON file: expected a non-empty list")
        sys.exit(1)

    return command


def compile_project(data):
    command = "javac"

    if data["dependencies"]["enable"]:
        command = use_dependencies(data["dependencies"], command)
        command += " -d " + data["destination-class-path"] + " "

    src_path = data["src-path"]

    for i in data["src-code"]:
        result = subprocess.run(
            f"find {src_path} -name {i}",
            shell=True,
            capture_output=True,
            text=True
        )

        if result.stdout:
            command += result.stdout.strip() + " "
        else:
            print("\033[31m[ERROR]\033[0m source file not found: " + i)
            print("\033[33m[INFO]\033[0m Searched in: "+src_path)
            print("\033[33m[HINT]\033[0m Make sure the file exists and the name matches exactly (case-sensitive)")
            sys.exit(1)

    return command


def execute_project(data):
    command = "java"

    if data["dependencies"]["enable"]:
        command = use_dependencies(data["dependencies"], command)

    if data["main-class"] == "":
        print("\033[31m[ERROR] \033[0m'main-class' field is empty")
        sys.exit(1)

    command += " -cp " + data["dependencies"]["class-path-entry"]["path"][0]
    command += " " + data["main-class"]
    return command


# Load JSON configuration
if args.file is None:
    try:
        with open("properties.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError as e:
        print(e)
        sys.exit(1)
else:
    try:
        with open(args.file, "r") as file:
            data = json.load(file)
    except FileNotFoundError as e:
        print(e)
        sys.exit(1)

if args.compile:
    command = compile_project(data)
    if args.verbose:
        print("\033[33m[COMMAND] \033[0m" + command + "\n\033[32mcompiling...\033[0m")
    subprocess.run(command, shell=True)

elif args.execute:
    command = execute_project(data)
    if args.verbose:
        print("\033[33m[COMMAND] \033[0m" + command + "\n\033[32mexecuting...\033[0m")
    subprocess.run(command, shell=True)