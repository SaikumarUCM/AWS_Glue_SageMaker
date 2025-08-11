# Sensor Data Pipeline with AWS Glue & SageMaker

## Overview

This project demonstrates a complete end-to-end data pipeline using AWS services:

- Generate sample sensor data with timestamps, temperature, and humidity
- Upload raw data and AWS Glue ETL scripts to an S3 bucket
- Use **AWS Glue Job 1** to clean the raw data (remove invalid/null entries)
- Automatically trigger **AWS Glue Job 2** to aggregate data in 5-minute windows calculating average temperature and humidity
- Save processed data as Parquet files back to S3
- Trigger an **AWS SageMaker** training job on the aggregated data to train a machine learning model (using XGBoost)
- Save the trained model artifacts to S3 for deployment or further use
