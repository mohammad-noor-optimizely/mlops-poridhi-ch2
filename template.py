"""
Template Script for Creating MLOps Project Structure

This script creates the directory structure and files for an MLOps modular project.
Run this script to set up the project structure from scratch.
"""
import os
from pathlib import Path

# Project name
project_name = "src"

# List of files and directories to create
list_of_files = [
    # Source package
    f"{project_name}/__init__.py",
    f"{project_name}/exception.py",
    f"{project_name}/logger.py",
    f"{project_name}/utils.py",
    
    # Components
    f"{project_name}/components/__init__.py",
    f"{project_name}/components/data_ingestion.py",
    f"{project_name}/components/data_transformation.py",
    f"{project_name}/components/data_validation.py",
    f"{project_name}/components/model_trainer.py",
    
    # Pipelines
    f"{project_name}/pipelines/__init__.py",
    f"{project_name}/pipelines/training_pipeline.py",
    f"{project_name}/pipelines/prediction_pipeline.py",
    
    # Root level files
    "main.py",
    "setup.py",
    "requirements.txt",
    "README.md",
    ".gitignore",
    
    # Artifacts directories (created as placeholders)
    "artifacts/data/.gitkeep",
    "artifacts/models/.gitkeep",
    "artifacts/validation/.gitkeep",
    "artifacts/predictions/.gitkeep",
    
    # Logs directory
    "logs/.gitkeep",
    
    # Notebooks directory
    "notebooks/.gitkeep",
    
    # Config directory
    "config/.gitkeep",
]


def create_project_structure():
    """Create the project directory structure and files."""
    for filepath in list_of_files:
        filepath = Path(filepath)
        filedir = filepath.parent
        
        # Create directory if it doesn't exist
        if filedir != Path("."):
            os.makedirs(filedir, exist_ok=True)
            print(f"Created directory: {filedir}")
        
        # Create file if it doesn't exist or is empty
        if not filepath.exists() or filepath.stat().st_size == 0:
            filepath.touch()
            print(f"Created file: {filepath}")
        else:
            print(f"File already exists: {filepath}")


if __name__ == "__main__":
    print("=" * 60)
    print("Creating MLOps Project Structure")
    print("=" * 60)
    
    create_project_structure()
    
    print("=" * 60)
    print("Project structure created successfully!")
    print("=" * 60)
