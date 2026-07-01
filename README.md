# Uptime Monitor MVP

A lightweight, stateful synthetic monitoring MVP designed for rapid deployment and execution velocity.

## 🚀 1-Line Setup
This environment is fully containerized for local orchestration. To spin up the backend API and frontend dashboard, run:

```bash
docker compose up --build
```

The dashboard will immediately be available at http://localhost.
🧪 System Verification & Testing Steps

To verify the state tracking engine, follow these steps:

    Open the UI at http://localhost.

    Test a Healthy State: Enter a valid URL (e.g., https://example.com) and click Add. Within 10 seconds, the dashboard will poll the backend and display an UP status with the exact latency.

    Test a Down State: Enter an invalid or unreachable URL (e.g., https://this-will-fail-12345.com). The backend will safely catch the resolution failure, and the dashboard will update to a red DOWN status on the next poll.

☁️ Deployment Sketch (AWS Fargate)

If pushing this MVP to a production cloud environment, I would bypass heavy Kubernetes orchestration and opt for a serverless container topology using AWS ECS (Fargate) to minimize operational overhead.

Architectural Flow:

    Frontend: Hosted statically via AWS S3 + CloudFront for global edge caching and zero-compute overhead.

    Backend API: Deployed as a Fargate Task on AWS ECS, placed in private subnets, and exposed via an Application Load Balancer (ALB).

Hypothetical Terraform Snippet (Backend Compute):

Terraform
```
resource "aws_ecs_task_definition" "backend" {
  family                   = "uptime-monitor-backend"
  requires_compatibilities = ["FARGATE"]
  network_mode             = "awsvpc"
  cpu                      = 256
  memory                   = 512

  container_definitions = jsonencode([{
    name      = "api"
    image     = "${aws_ecr_repository.backend.repository_url}:latest"
    essential = true
    portMappings = [{
      containerPort = 8000
      hostPort      = 8000
    }]
  }])
}

```

🤖 AI Collaboration Log

Please see the AI_LOG.md file in the repository root for a complete breakdown of the AI tooling stack, raw prompts, and architectural course corrections made during development.
