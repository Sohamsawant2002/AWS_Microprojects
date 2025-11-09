# S3 File Sharing Link Generator using AWS Lambda

This project is a serverless file-sharing application using **AWS Lambda** and **Amazon S3**.  
It generates **pre-signed URLs** that allow users to **upload files securely** to an S3 bucket without making it public.

---

## Project Overview
- **Lambda Function:** `generatePresignedUrl`  
- **S3 Bucket:** `soham-file-share`  
- **Goal:** Allow secure, time-limited file uploads to S3

---

## How It Works
1. Lambda function receives a request (event) with an optional `fileName`.  
2. If `fileName` is not provided, a unique ID (`uuid`) is generated.  
3. Lambda generates a **pre-signed URL** valid for 1 hour that allows uploading the file to the specified S3 bucket.  
4. Returns JSON containing:
   - `uploadUrl` → URL to upload the file
   - `fileName` → name of the file in the bucket

---

## AWS Services Used
- AWS Lambda  
- Amazon S3  
- IAM Role (Lambda permission to put objects in S3)  
- API Gateway (optional to expose Lambda as a REST endpoint)

---

## Example API Request
```json
POST /generate-upload-url
{
  "fileName": "mydocument.pdf"
}
