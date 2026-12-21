# AI Video SaaS

An AI-powered web app that generates short videos for social media
(Instagram, WhatsApp) from photos of a speaker and their environment.
Built step by step as a cloud/DevOps portfolio project on AWS.

## How it works

1. The customer uploads photos of the speaker and the environment
   (office, car, a house, etc.)
2. The customer chooses the content they want
3. The app generates videos automatically using AWS services

## Tech stack (planned)

- **App:** Python, FastAPI
- **Containers:** Docker
- **Cloud:** AWS (S3, ECR, ECS Fargate, RDS, Step Functions, Polly, Bedrock)
- **Infrastructure as Code:** Terraform
- **CI/CD:** GitHub Actions
- **Payments:** Stripe (test mode)
- **Monitoring:** CloudWatch

## Roadmap

- [x] Stage 0: Repository and README
- [ ] Stage 1: Local app (FastAPI)
- [ ] Stage 2: Dockerfile
- [ ] Stage 3: S3 and ECR
- [ ] Stage 4: Infrastructure with Terraform
- [ ] Stage 5: CI/CD pipeline
- [ ] Stage 6: Workflow with Step Functions, Polly, Rekognition
- [ ] Stage 7: Bedrock integration
- [ ] Stage 8: Stripe test mode and monitoring

## Note

This project does not generate lip-synced avatars. Videos are built from
photos, synthetic voice (Amazon Polly) and subtitles.

## Author

Amir Hussain, Cloud & DevOps Engineer in Dubai