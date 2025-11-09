# Project 01 - Static Website Hosting on Amazon S3

## Objective
Host a static HTML website featuring a Ganpati Bappa image on an Amazon S3 bucket and make it publicly accessible through a URL.

## Project Overview
This project demonstrates how to deploy a static website using AWS S3.  
The website contains a single HTML page with an image and a short message dedicated to Ganpati Bappa.

The site includes:
- A centered heading “Ganpati Bappa Morya!”
- An image of Ganpati (ganpati.jpg)
- A short message: “Wishing everyone happiness and blessings!”

## AWS Services Used
- Amazon S3 — for hosting static content (HTML, CSS, images)
- AWS Management Console — for configuration

## Steps to Build
1. Created an S3 bucket named `ganpati-static-site` (any unique name).
2. Uploaded `index.html` and `ganpati.jpg` to the bucket.
3. Disabled “Block all public access.”
4. Updated the bucket policy to allow public read access.
5. Enabled static website hosting and obtained the public endpoint URL.

## Output
Website successfully hosted and publicly accessible at:  
[Your S3 Website URL here]

## Screenshots
Included in the `screenshots/` folder:
- `1_bucket.png` — S3 bucket list
- `2_permissions.png` — Bucket permissions
- `3_website.png` — Hosted Ganpati Bappa webpage

## Result
A fully hosted static webpage on AWS S3 that can be accessed publicly, demonstrating how to deploy and configure a static website using AWS services.
