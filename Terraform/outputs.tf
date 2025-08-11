output "s3_bucket_name" {
  description = "Name of the S3 bucket"
  value       = aws_s3_bucket.data_bucket.bucket
}

output "glue_job1_name" {
  value = aws_glue_job.job1.name
}

output "glue_job2_name" {
  value = aws_glue_job.job2.name
}
