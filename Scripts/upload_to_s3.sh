#!/bin/bash

BUCKET_NAME=your-bucket-name

# Upload sample data
aws s3 cp sensor_data.csv s3://$BUCKET_NAME/input/sensor_data.csv

# Upload Glue scripts
aws s3 cp ../terraform/glue-job-scripts/job1.py s3://$BUCKET_NAME/glue-scripts/job1.py
aws s3 cp ../terraform/glue-job-scripts/job2.py s3://$BUCKET_NAME/glue-scripts/job2.py

echo "Upload complete."
