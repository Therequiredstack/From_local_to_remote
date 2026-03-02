import warnings
warnings.filterwarnings("ignore")

import os
import pkgutil
import inspect
import importlib
import langchain_core


def extract_classes_from_package(package):
    class_map = {}

    package_path = package.__path__
    package_name = package.__name__

    for _, module_name, _ in pkgutil.walk_packages(package_path, package_name + "."):
        try:
            module = importlib.import_module(module_name)
        except Exception:
            continue

        for name, obj in inspect.getmembers(module, inspect.isclass):
            # Only include classes defined inside langchain_core
            if obj.__module__.startswith(package_name):
                bases = [base.__name__ for base in obj.__bases__]
                class_map[obj.__name__] = bases

    return class_map


if __name__ == "__main__":

    print("Scanning package:", langchain_core.__name__)

    classes = extract_classes_from_package(langchain_core)

    print("\nTotal classes found:", len(classes))

    print("\n========== CLASSES ==========\n")
    for cls, bases in sorted(classes.items()):
        print(f"{cls} -> {bases}")
