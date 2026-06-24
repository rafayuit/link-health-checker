.PHONY: help build test run stop clean deploy-local infra-plan infra-apply

help:
	@echo ""
	@echo "  make build          Build Docker image"
	@echo "  make test           Run unit tests"
	@echo "  make run            Start full stack (app + prometheus + grafana)"
	@echo "  make stop           Stop all containers"
	@echo "  make clean          Remove containers and volumes"
	@echo "  make deploy-local   Deploy to local Kubernetes (requires kubectl)"
	@echo "  make infra-plan     Terraform plan (dry run)"
	@echo "  make infra-apply    Terraform apply (provisions AWS EKS)"
	@echo ""

build:
	docker build -t link-health-checker:local ./app

test:
	cd app && pip install -r requirements.txt -q && pytest test_app.py -v

run:
	docker compose up --build -d
	@echo ""
	@echo "  App:        http://localhost:5000/check"
	@echo "  Prometheus: http://localhost:9090"
	@echo "  Grafana:    http://localhost:3000  (admin / admin123)"
	@echo ""

stop:
	docker compose stop

clean:
	docker compose down -v --remove-orphans

deploy-local:
	kubectl apply -f k8s/
	kubectl rollout status deployment/link-checker -n link-checker

infra-plan:
	cd terraform && terraform init && terraform plan

infra-apply:
	cd terraform && terraform init && terraform apply -auto-approve
