# Task-2-Static-Website-Deployment-and-Automation
Week 1 internship project covering AWS S3 static website hosting, CDN integration, and EC2 automation using Python and Boto3.

## Overview

This project demonstrates the deployment of a static website using Amazon S3 and the development of a Python automation script for managing AWS EC2 instances. The task focuses on cloud hosting, automation, and cost optimization.

## Objectives

- Deploy a static website using Amazon S3.
- Configure static website hosting and access permissions.
- Develop a Python automation script using Boto3.
- Retrieve and filter EC2 instances using tags.
- Generate resource summaries for monitoring and cost optimization.

---

## Part 1: Static Website Deployment

### Description

An Amazon S3 bucket was created and configured for static website hosting. Website files were uploaded, and the required permissions were applied to make the site publicly accessible. The deployed website was successfully accessed through the generated endpoint URL.

### Technologies Used

- Amazon S3
- Static Website Hosting
- IAM Policies
- HTML

### Outcome

- Created and configured an S3 bucket.
- Enabled static website hosting.
- Uploaded website files.
- Applied bucket access policies.
- Successfully hosted a static website.

---

## Part 2: EC2 Automation Script

### Description

A Python automation script was developed using Boto3 to retrieve EC2 instance details, apply tag-based filtering, and generate a resource summary for monitoring and cost optimization.

### Technologies Used

- Python
- Boto3
- AWS CLI
- Amazon EC2
- Git & GitHub

### Outcome

- Installed and configured Boto3.
- Connected Python with AWS services.
- Retrieved EC2 instance details.
- Implemented tag-based filtering.
- Generated resource summary reports.

---

## Project Structure

```text
Task-2/
│
├── Static-Website/
│   ├── index.html
│   └── Screenshots/
│
├── AWS-Dev-Automation/
│   ├── ec2_cost_report.py
│   ├── requirements.txt
│   └── Screenshots/
│
└── README.md
```
## Prerequisites

Before running the automation script, ensure the following tools are installed:

- Python 3.x
- AWS CLI
- Boto3 Python Library
- AWS IAM User with Programmatic Access

## Installation

Install the required dependency:

```bash
pip install boto3
```

## AWS CLI Configuration

Configure AWS CLI using IAM credentials:

```bash
aws configure
```

Provide:
- AWS Access Key ID
- AWS Secret Access Key
- Default Region
- Output Format

## Verify Configuration

```bash
aws sts get-caller-identity
```

## Run the Script

```bash
python ec2_cost_report.py
```

## Learning Outcomes

- Static website hosting using Amazon S3
- IAM permission management
- Python cloud automation
- AWS SDK (Boto3)
- EC2 resource monitoring
- Git and GitHub workflow

## Author

Devops Internship - Week 1
