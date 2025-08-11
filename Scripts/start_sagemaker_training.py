import boto3
import time

sagemaker = boto3.client('sagemaker', region_name='us-east-1')

training_job_name = 'sensor-data-train-' + str(int(time.time()))
role_arn = 'arn:aws:iam::your-account-id:role/your-sagemaker-role'
input_s3_path = 's3://your-bucket-name/processed/aggregated_sensor_data/'
output_s3_path = 's3://your-bucket-name/model-artifacts/'

response = sagemaker.create_training_job(
    TrainingJobName=training_job_name,
    AlgorithmSpecification={
        'TrainingImage': '382416733822.dkr.ecr.us-east-1.amazonaws.com/xgboost:latest',
        'TrainingInputMode': 'File'
    },
    RoleArn=role_arn,
    InputDataConfig=[
        {
            'ChannelName': 'train',
            'DataSource': {
                'S3DataSource': {
                    'S3DataType': 'S3Prefix',
                    'S3Uri': input_s3_path,
                    'S3DataDistributionType': 'FullyReplicated'
                }
            },
            'ContentType': 'text/csv'
        }
    ],
    OutputDataConfig={
        'S3OutputPath': output_s3_path
    },
    ResourceConfig={
        'InstanceType': 'ml.m5.large',
        'InstanceCount': 1,
        'VolumeSizeInGB': 10
    },
    StoppingCondition={
        'MaxRuntimeInSeconds': 3600
    }
)

print(f"Started SageMaker training job: {training_job_name}")
