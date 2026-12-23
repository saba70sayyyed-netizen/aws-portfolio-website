# My Portfolio Website on AWS

A personal portfolio website hosted on an Amazon EC2 server inside a VPC that I created. This is my first cloud project.

## Architecture

Visitor → Internet → Internet Gateway → Public Subnet → EC2 (Nginx) → Portfolio page

## What I used

| Part | Detail |
|---|---|
| Region | ap-south-1 (Mumbai) |
| VPC | saba-portfolio-vpc (10.0.0.0/16) |
| Subnet | Public subnet in ap-south-1a |
| Server | EC2 t3.micro, Amazon Linux 2023 |
| Web server | Nginx |
| Security group | HTTP (80) from anywhere, SSH (22) only from EC2 Instance Connect |

## Steps

1. Created a VPC with a public subnet, without a NAT gateway to avoid extra cost.
2. Launched an EC2 instance in the public subnet with a public IP.
3. Added security group rules for HTTP and SSH.
4. Connected using EC2 Instance Connect.
5. Installed and started Nginx:

```bash
sudo dnf install -y nginx
sudo systemctl enable --now nginx
```

6. Replaced the default page at `/usr/share/nginx/html/index.html` with my portfolio.

## What I learned

- How a VPC, subnet and security group work together
- How to launch and connect to a Linux server
- How to host a website with Nginx
- How to control cloud costs by stopping unused resources

## Screenshots

_Add your website and EC2 instance screenshots here._

## Next step

Phase 2: add a serverless feature using Lambda, API Gateway and DynamoDB.
