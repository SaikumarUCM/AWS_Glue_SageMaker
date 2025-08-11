import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from pyspark.context import SparkContext
from pyspark.sql.functions import window, avg, col
from pyspark.sql.types import TimestampType

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

input_path = "s3://your-bucket-name/cleaned/clean_sensor_data/"
output_path = "s3://your-bucket-name/processed/aggregated_sensor_data/"

df = spark.read.parquet(input_path)

df = df.withColumn("timestamp", col("timestamp").cast(TimestampType()))
df = df.withColumn("temperature", col("temperature").cast("double"))
df = df.withColumn("humidity", col("humidity").cast("double"))

agg_df = df.groupBy(window("timestamp", "5 minutes")) \
    .agg(
        avg("temperature").alias("avg_temperature"),
        avg("humidity").alias("avg_humidity")
    ) \
    .select(
        col("window.start").alias("window_start"),
        col("window.end").alias("window_end"),
        "avg_temperature",
        "avg_humidity"
    )

agg_df.write.mode("overwrite").parquet(output_path)
