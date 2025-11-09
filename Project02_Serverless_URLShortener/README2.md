# Serverless URL Shortener using AWS Lambda, API Gateway and DynamoDB

This project is a simple URL shortener built using AWS serverless services.  
When a long URL is submitted, a short link is generated using Lambda and stored in DynamoDB.  
Accessing the short link redirects to the original URL.

---

## Project Overview
- **Frontend / Trigger:** API Gateway endpoint
- **Backend:** AWS Lambda (Python)
- **Database:** DynamoDB for storing original and shortened URLs
- **Storage:** None required (fully serverless)
- **Goal:** Convert a long URL into a short one and redirect users.

---

## Steps to Implement
1. Created a new Lambda function (`lambda_function.py`) in AWS Console.
2. Added the Python code for generating short IDs and storing them in DynamoDB.
3. Set up API Gateway:
   - POST method for creating short URLs.
   - GET method for redirecting to original URLs.
4. Connected API Gateway to Lambda.
5. Deployed the API and tested with sample URLs.

---

## AWS Services Used
- AWS Lambda  
- Amazon API Gateway  
- Amazon DynamoDB  
- IAM (for permissions)

---

## Output
- Input: Long URL → *https://example.com/some/long/link*  
- Output: Shortened URL → *https://abcd1234.execute-api.amazonaws.com/dev/short/xyz123*

---

## Screenshots
*(Add your screenshots later here — e.g., Lambda setup, DynamoDB table, API Gateway test, etc.)*

---

## Files in This Project
- `lambda_function.py` → Lambda backend code  
- `README.md` → Project documentation
