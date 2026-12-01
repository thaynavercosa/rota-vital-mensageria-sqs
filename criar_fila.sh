#!/usr/bin/env bash
set -e

export AWS_ACCESS_KEY_ID=x
export AWS_SECRET_ACCESS_KEY=x
export AWS_DEFAULT_REGION=us-east-1

aws sqs create-queue \
  --queue-name guias \
  --attributes VisibilityTimeout=15 \
  --endpoint-url http://localhost:9324
