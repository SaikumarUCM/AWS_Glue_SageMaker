provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "data_bucket" {
  bucket = var.bucket_name
  acl    = "private"
}

# IAM Role for Glue
resource "aws_iam_role" "glue_role" {
  name = "glue-service-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17",
    Statement = [{
      Effect    = "Allow",
      Principal = { Service = "glue.amazonaws.com" },
      Action    = "sts:AssumeRole"
    }]
  })
}

resource "aws_iam_role_policy_attachment" "glue_policy_attach" {
  role       = aws_iam_role.glue_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole"
}

resource "aws_iam_policy" "glue_s3_access" {
  name        = "GlueS3AccessPolicy"
  description = "Allow Glue to read/write to S3"

  policy = jsonencode({
    Version = "2012-10-17",
    Statement = [{
      Effect   = "Allow",
      Action   = [
        "s3:GetObject",
        "s3:PutObject",
        "s3:ListBucket"
      ],
      Resource = [
        aws_s3_bucket.data_bucket.arn,
        "${aws_s3_bucket.data_bucket.arn}/*"
      ]
    }]
  })
}

resource "aws_iam_role_policy_attachment" "glue_s3_attach" {
  role       = aws_iam_role.glue_role.name
  policy_arn = aws_iam_policy.glue_s3_access.arn
}

# Glue Job 1 - Data Cleaning
resource "aws_glue_job" "job1" {
  name             = "glue-job1-clean-data"
  role_arn         = aws_iam_role.glue_role.arn
  command {
    name            = "glueetl"
    script_location = "s3://${var.bucket_name}/glue-scripts/job1.py"
    python_version  = "3"
  }
  glue_version = "3.0"
  max_capacity = 2
  max_retries = 1
  timeout     = 10
}

# Glue Job 2 - Aggregation
resource "aws_glue_job" "job2" {
  name             = "glue-job2-aggregate-data"
  role_arn         = aws_iam_role.glue_role.arn
  command {
    name            = "glueetl"
    script_location = "s3://${var.bucket_name}/glue-scripts/job2.py"
    python_version  = "3"
  }
  glue_version = "3.0"
  max_capacity = 2
  max_retries = 1
  timeout     = 10
}

# Trigger job2 after job1 success
resource "aws_glue_trigger" "trigger_job2" {
  name       = "trigger-job2-after-job1"
  type       = "CONDITIONAL"
  start_on_creation = true

  actions {
    job_name = aws_glue_job.job2.name
  }

  predicate {
    conditions {
      job_name = aws_glue_job.job1.name
      state    = "SUCCEEDED"
    }
  }
}
