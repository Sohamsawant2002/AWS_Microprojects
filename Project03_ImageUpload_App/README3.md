# Serverless To-Do App using AWS Lambda, API Gateway, and DynamoDB

This project is a simple serverless To-Do application where users can create, view, update, and delete tasks.  
All the backend logic is handled by AWS Lambda functions, and the data is stored in DynamoDB.  
The API Gateway is used to expose REST endpoints that the frontend or Postman can call.

---

## Project Overview
- **Frontend:** Simple HTML/JS page or Postman for testing
- **Backend:** AWS Lambda functions (Node.js or Python)
- **Database:** DynamoDB table for tasks
- **Goal:** Build a CRUD (Create, Read, Update, Delete) API using AWS serverless services

---

## Steps to Implement
1. Created a DynamoDB table named `ToDoTable` with `taskId` as the primary key.
2. Built four Lambda functions:
   - **CreateTask** → Adds a new task
   - **GetTasks** → Fetches all tasks
   - **UpdateTask** → Edits a task
   - **DeleteTask** → Removes a task
3. Connected all functions to API Gateway and assigned proper HTTP methods:
   - POST → Create task  
   - GET → Get all tasks  
   - PUT → Update task  
   - DELETE → Delete task
4. Deployed the API and tested endpoints using Postman.

---

## AWS Services Used
- AWS Lambda  
- Amazon API Gateway  
- Amazon DynamoDB  
- IAM (for permissions)

---

## Output Example
**POST /tasks**
```json
{
  "taskId": "1",
  "title": "Go to the gym",
  "status": "pending"
}
