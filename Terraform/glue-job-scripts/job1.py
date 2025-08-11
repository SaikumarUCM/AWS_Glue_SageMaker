import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from pyspark.context import SparkContext
from pyspark.sql.functions import col

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

input_path = "s3://your-bucket-name/input/sensor_data.csv"
output_path = "s3://your-bucket-name/cleaned/clean_sensor_data/"

df = spark.read.option("header", "true").csv(input_path)

cleaned_df = df.filter(
    (col("temperature").isNotNull()) &
    (col("humidity").isNotNull()) &
    (col("temperature").cast("double").isNotNull()) &
    (col("humidity").cast("double").isNotNull())
)

cleaned_df.write.mode("overwrite").parquet(output_path)
