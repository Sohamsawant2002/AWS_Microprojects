# Visitor Counter using AWS Lambda and DynamoDB

This project is a simple serverless **Visitor Counter** using AWS Lambda and DynamoDB.  
Every time the Lambda function is triggered, it increments a counter in the DynamoDB table and returns the current visitor count.

---

## Project Overview
- **Lambda Function:** `VisitorCounterFunction`  
- **Database:** DynamoDB table named `VisitorCount`  
- **Region:** ap-south-1  
- **Goal:** Track the number of visitors in a fully serverless setup

---

## How It Works
1. The Lambda function is triggered via API Gateway (or any AWS service).  
2. The function checks the DynamoDB table for a record with `id = '001'`.  
3. If the record exists, the count is incremented by 1. If not, it creates a new record with count = 1.  
4. The updated count is stored back in DynamoDB.  
5. Lambda returns the visitor count as the response.

---

## Lambda Code Highlights
- Uses **boto3** to interact with DynamoDB.  
- Handles both creating and updating the count.  
- Includes basic error handling to return a 500 status code if something goes wrong.

---

## AWS Services Used
- **AWS Lambda** – Executes the counter logic.  
- **Amazon DynamoDB** – Stores the visitor count.  
- **API Gateway** (optional) – To trigger Lambda from a URL.  
- **IAM Role** – Grants Lambda access to DynamoDB.

---

## Output Example
**Success Response**
