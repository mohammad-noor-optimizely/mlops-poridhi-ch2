#!/bin/bash

list_of_files=(
    "src/__init__.py"
    "src/pipelines/__init__.py"
    "src/pipelines/prediction_pipeline.py"
    "src/pipelines/training_pipeline.py"
    "src/exception.py"
    "src/logger.py"
    "src/utils.py"
    "main.py"
    "src/components/__init__.py"
    "src/components/data_ingestion.py"
    "src/components/data_validation.py"
    "src/components/data_transformation.py"
    "src/components/model_trainer.py"
)



for file in "${list_of_files[@]}"; do 
    filedir=$(dirname "$file")
    filename=$(basename "$file")
    if [ ! -d "$filedir" ] && [ "$filedir" != "." ]; then
        echo "Creating directory: $filedir"
        mkdir -p "$filedir"
    fi

    if [ ! -e "$file" ] || [ ! -s "$file" ]; then
        touch "$file"
        echo "creating empty file: $file"
    else
        echo "$file already exists"
    fi

done 