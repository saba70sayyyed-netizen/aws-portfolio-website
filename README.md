# My Portfolio Website on AWS

A portfolio website on Amazon EC2 inside my own VPC, with a serverless visitor counter.

## Architecture

- Website: Visitor → Internet Gateway → Public Subnet → EC2 (Nginx)
- Counter: Browser → API Gateway → Lambda → DynamoDB

## Services used

| Service | Detail |
|---|---|
| VPC | 10.0.0.0/16 with a public subnet, ap-south-1 (Mumbai) |
| EC2 | t3.micro, Amazon Linux 2023, Nginx |
| Security group | HTTP (80) from anywhere, SSH (22) from EC2 Instance Connect only |
| API Gateway | HTTP API, GET /visits |
| Lambda | Python function (lambda_function.py) |
| DynamoDB | Table visitor-count, partition key id |

## What I learned

- Building a network and hosting a website on a Linux server
- Connecting an API, a serverless function and a database
- Controlling cost by stopping unused resources

## Future improvements

- Give Lambda a least-privilege role (it currently uses a broad one)
- Add HTTPS
