# Serverless Contact Form using AWS Lambda and SES

This project is a backend-only serverless contact form using **AWS Lambda** and **Amazon SES**.  
The Lambda function receives form submissions via API Gateway, sends an email notification to your verified email, and returns a success message.  
No frontend is required.

---

## Project Overview
- **Lambda Function:** `ContactFormHandler`  
- **Email Service:** Amazon SES (Simple Email Service)  
- **Goal:** Receive form submissions and automatically send email notifications.

---

## How It Works
1. A user submits a form (or sends a POST request) with JSON containing:
   - `name`
   - `email`
   - `message`
2. API Gateway triggers the Lambda function.  
3. Lambda parses the JSON and sends an email via SES to the designated recipient.  
4. Returns a JSON response:
   - Success: `{ "message": "Email sent successfully!" }`  
   - Error: `{ "error": "<error message>" }`

---

## Lambda Code Highlights
- Uses **boto3** to interact with Amazon SES.  
- `FROM_EMAIL` must be verified in SES (can be the same as the recipient).  
- Returns CORS headers to allow frontend connections (if added later).  
- Handles errors with status code 500.

---

## AWS Services Used
- AWS Lambda  
- Amazon SES  
- Amazon API Gateway (to expose POST endpoint)  
- IAM Role (Lambda permission to send emails via SES)

---

## Example API Request
```json
POST /contact
{
  "name": "John Doe",
  "email": "john@example.com",
  "message": "Hello, I am interested in your services."
}
