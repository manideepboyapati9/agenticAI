import importlib
import logging

REQUIRED_PACKAGES = [
    "langchain",
    "langchain_groq",
    "fastapi",
    "chromadb",
    "pydantic",
]

def validate_dependencies():
    for package in REQUIRED_PACKAGES:
        try:
            importlib.import_module(package)
        except ImportError:
            raise RuntimeError(f"Missing required package: {package}")
    logging.info("All required dependencies are installed.")

