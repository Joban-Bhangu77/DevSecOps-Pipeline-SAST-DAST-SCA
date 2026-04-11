<<<<<<< HEAD
# 🚀 DevSecOps Pipeline (SAST + Jenkins + SonarQube)

![DevSecOps](https://img.shields.io/badge/DevSecOps-Pipeline-blue)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Jenkins](https://img.shields.io/badge/Jenkins-Automation-red)
![Security](https://img.shields.io/badge/SAST-SonarQube-green)

---

## 🧠 Overview

This project demonstrates a **real-world DevSecOps pipeline** implementing **Static Application Security Testing (SAST)** using:

- 🔐 SonarQube for code analysis
- ⚙️ Jenkins for CI/CD automation
- 🐳 Docker for containerization

---

## 📖 Full Practical Article

👉 Read the complete step-by-step implementation here:  
https://medium.com/p/459f95331efc?postPublishedType=initial

---

## 🎯 Objectives

- Detect vulnerabilities early (Shift Left Security)
- Automate security scans in CI/CD
- Build production-style DevSecOps workflow

---

## 🏗️ Architecture

Developer Code → Jenkins → SonarQube → Analysis Report → Quality Gate

---

## 📁 Project Structure

DevSecOps-Pipeline/
│
├── app.py
├── Dockerfile
├── Jenkinsfile
└── README.md

---

## ⚙️ Prerequisites

Ensure you have:

- Docker installed
- Git (optional)
- Basic CI/CD knowledge

---

## 🚀 Setup Guide

### 🔹 Step 1: Run SonarQube

docker run -d -p 9000:9000 sonarqube:community

Access: http://localhost:9000  
Default login: admin / admin

---

### 🔐 Step 2: Generate Token

My Account → Security → Generate Token

---

### 🔹 Step 3: Run Jenkins

docker run -d \
  --name jenkins \
  -p 8080:8080 \
  -p 50000:50000 \
  -u root \
  -v //var/run/docker.sock:/var/run/docker.sock \
  -v jenkins_home:/var/jenkins_home \
  jenkins-docker

---

### 🔐 Step 4: Add Credentials

Manage Jenkins → Credentials → Global  
Add Secret Text with ID: sonar-token

---

## 🧪 Sample App

```python
from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "DevSecOps Pipeline Running 🚀"

@app.route("/ping")
def ping():
    host = request.args.get("host")
    return os.popen(f"ping -c 1 {host}").read()

API_KEY = "12345-SECRET-KEY"

@app.route("/secret")
def secret():
    return f"Secret key: {API_KEY}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
=======
# 🚀 Cloud-Native DevOps Platform  
### From Code to Kubernetes — A Complete CI/CD Journey

---

## 🌟 Introduction

In modern software engineering, delivering applications quickly and reliably is just as important as building them. Manual deployments are no longer sustainable, especially when systems need to scale and evolve continuously.

This project demonstrates a complete DevOps pipeline that automates the entire lifecycle of an application from source code to production deployment on Kubernetes.

Instead of focusing on individual tools, this project shows how GitHub, Jenkins, Docker, Kubernetes, and AWS EKS work together as one system.

---

## 🎥 Project Demonstration

For a complete practical walkthrough of this project, refer to the full detailed guide:

👉 https://medium.com/@jobanjitsinghamritsar/from-code-to-kubernetes-building-a-complete-ci-cd-pipeline-with-jenkins-docker-kubernetes-80c59327b683

📌 This link is also included inside the **TASK.md** file for step-by-step tracking and execution.

---

## 🧭 The Big Picture

Every code change flows automatically through a pipeline and becomes a running application.

GitHub → Jenkins → Docker → DockerHub → Kubernetes (Kind → AWS EKS)

This ensures:
- Faster deployments  
- Consistency across environments  
- Minimal manual effort  

---

## 🧱 Project Workflow Explained

The process begins when code is pushed to GitHub. Jenkins detects the change and triggers a pipeline. Docker builds a container image and pushes it to DockerHub. Kubernetes then pulls the image and deploys it.

This same process works both locally and in the cloud, making the system reliable and production-ready.

---

## 🚀 Step-by-Step Implementation Guide

Follow each step carefully and execute the commands one by one.

---

### Step 1 — Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/cloud-native-devops-platform.git
cd cloud-native-devops-platform
>>>>>>> f96d19f187794785afce82204f542913157a87cc
```

---

<<<<<<< HEAD
## ⚙️ Jenkins Pipeline

```groovy
pipeline {
    agent any

    stages {
        stage('SAST - SonarQube Scan') {
            steps {
                withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                    sh '''
                    docker run --rm \
                      -e SONAR_HOST_URL=http://host.docker.internal:9000 \
                      -e SONAR_TOKEN=$SONAR_TOKEN \
                      -v "$PWD":/usr/src \
                      sonarsource/sonar-scanner-cli \
                      -Dsonar.projectKey=devsecops-pipeline \
                      -Dsonar.sources=.
                    '''
                }
            }
        }
    }
}
=======
### Step 2 — Build Docker Image

This step packages the application into a container.

```bash
docker build -t <dockerhub-username>/flask-app .
>>>>>>> f96d19f187794785afce82204f542913157a87cc
```

---

<<<<<<< HEAD
## 📊 Results

- Vulnerabilities detected
- Quality Gate enforced

---

## 🔐 Best Practices

- Use credentials (never hardcode secrets)
- Integrate SAST early
- Combine SAST + DAST + SCA

---

=======
### Step 3 — Login to DockerHub

Authenticate your Docker account.

```bash
docker login
```

---

### Step 4 — Push Image to DockerHub

Upload your image so Kubernetes can access it.

```bash
docker push <dockerhub-username>/flask-app
```

---

### Step 5 — Create Local Kubernetes Cluster

Set up a local cluster using Kind.

```bash
kind create cluster --name devops-cluster
```

---

### Step 6 — Deploy Application

Deploy the application into Kubernetes.

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

---

### Step 7 — Verify Deployment

Ensure everything is running.

```bash
kubectl get pods
kubectl get svc
```

---

### Step 8 — Access the Application

Forward the service port to your local machine.

```bash
kubectl port-forward service/flask-service 8080:80
```

Open in browser:
http://localhost:8080

---

### Step 9 — Run Jenkins for CI/CD

Start Jenkins container.

```bash
docker run -d -p 8081:8080 -p 50000:50000 jenkins/jenkins:lts
```

Then configure the pipeline using your GitHub repository.

---

### Step 10 — Deploy to AWS EKS

Move your application to a cloud environment.

```bash
eksctl create cluster --name devops-cluster --region us-east-1
```

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

---

### Step 11 — Verify Cloud Deployment

```bash
kubectl get nodes
kubectl get pods
kubectl get svc
```

---

## 🌍 Local to Cloud Transition

This project allows seamless movement from a local Kubernetes cluster to AWS EKS. The same configuration is reused, which reflects real-world DevOps practices.

---

## 🏗️ Infrastructure Approach

Infrastructure is managed using automation tools like Terraform and cloud-native services. This ensures repeatability, scalability, and consistency.

---

## 🚧 Challenges Faced

During implementation, several real-world issues were resolved:
- Jenkins and Kubernetes integration  
- Docker environment issues  
- AWS authentication challenges  
- Debugging CI/CD pipelines  

These helped strengthen troubleshooting skills.

---

## 🧠 Key Learnings

- CI/CD pipeline automation  
- Docker and Kubernetes integration  
- Cloud deployment workflows  
- DevOps troubleshooting strategies  

---

## ⭐ Final Thought

This project is not just about tools — it’s about understanding how modern systems are built, automated, and deployed in real-world environments.
>>>>>>> f96d19f187794785afce82204f542913157a87cc
