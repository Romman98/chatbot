#!/bin/bash
# set -xv

BUCKET_NAME="sales-bucket"
LOG_FILE="./LOG.txt"
CSV_FILE="sales.csv"

ENDPOINT="http://localhost:4566"

# Check if bucket exists
bucket_exists=$(aws --endpoint-url=$ENDPOINT s3 ls | grep -w "$BUCKET_NAME")

if [[ -z $bucket_exists ]]; then
    if aws --endpoint-url=$ENDPOINT s3 mb s3://"$BUCKET_NAME" 2>> "$LOG_FILE"; then
        echo "Bucket created successfully!"
    else
        echo "Error creating bucket"
        exit 1
    fi
else
    echo "Bucket already exists"
fi

# Upload file
if [[ -f "$CSV_FILE" ]]; then
    if aws --endpoint-url=$ENDPOINT s3 cp "$CSV_FILE" s3://"$BUCKET_NAME"/ 2>> "$LOG_FILE"; then
        echo "CSV uploaded successfully!"
    else
        echo "Error uploading CSV"
        exit 1
    fi
else
    echo "CSV file not found"
    exit 1
fi
