# 🚀 DevSecOps Pipeline (SAST - SonarQube + Jenkins)


![DevSecOps](https://img.shields.io/badge/DevSecOps-Pipeline-blue)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Jenkins](https://img.shields.io/badge/Jenkins-Automation-red)
![Security](https://img.shields.io/badge/SAST-SonarQube-green)

## 🏗️ DevSecOps SAST Pipeline Architecture

![DevSecOps Architecture](assets/devsecops-architecture.png)

---

## 🧠 Overview

This project demonstrates a **DevSecOps pipeline focused on SAST (Static Application Security Testing)** using:

- 🔐 SonarQube for code analysis  
- ⚙️ Jenkins for CI/CD automation  
- 🐳 Docker for containerized scanning  

⚠️ Note: DAST and Trivy will be added in future phases.

---

## 📖 Full Practical Article

👉 https://medium.com/p/459f95331efc?postPublishedType=initial

---

## 🎯 Objectives

- Shift security left in SDLC  
- Detect vulnerabilities in source code  
- Automate SAST scanning in CI/CD  
- Build production-style pipeline  

---

## 🏗️ Architecture

Developer Code → Jenkins → SonarQube → Report → Quality Gate

---

## 📁 Project Structure

```
DevSecOps-Pipeline/
│
├── app/
│   └── app.py
│
├── docker/
│   └── Dockerfile
│
├── jenkins/
│   └── Jenkinsfile
│
└── README.md
```

---

## ⚙️ Prerequisites

- Docker installed  
- Jenkins (Docker-based)  
- SonarQube running locally  

---

## 🚀 Setup Guide

---

### 🔹 Run SonarQube

```
docker run -d -p 9000:9000 sonarqube:community
```

Access: http://localhost:9000  
Default: admin / admin  

---

### 🔐 Generate Token

SonarQube → My Account → Security → Generate Token  

---

### 🔹 Run Jenkins

```
docker run -d \
  --name jenkins \
  -p 8080:8080 \
  -p 50000:50000 \
  -u root \
  -v //var/run/docker.sock:/var/run/docker.sock \
  -v jenkins_home:/var/jenkins_home \
  jenkins-docker
```

---

### 🔐 Add Credentials

Jenkins → Manage Jenkins → Credentials → Global  

- Kind: Secret Text  
- ID: sonar-token  
- Secret: Sonar token  

---

## 🧪 Sample Vulnerable Application

```
from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "DevSecOps Pipeline Running 🚀"

# Vulnerable endpoint
@app.route("/ping")
def ping():
    host = request.args.get("host")
    return os.popen(f"ping -c 1 {host}").read()

# Hardcoded secret
API_KEY = "12345-SECRET-KEY"

@app.route("/secret")
def secret():
    return f"Secret key: {API_KEY}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

---

## 🐳 Dockerfile

```
FROM python:3.9-slim

WORKDIR /app

COPY app/app.py .

RUN pip install flask

EXPOSE 5000

CMD ["python", "app.py"]
```

---

## ⚙️ Jenkins Pipeline (SAST Only)

```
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
```

---

## 📊 Results

### 🔐 SonarQube Findings

- 🔴 Command Injection  
- 🔴 Hardcoded Secrets  
- 🟠 Code Smells  

### 🚦 Quality Gate

- Fails when vulnerabilities exist  
- Helps enforce secure code practices  

---

## ⚠️ Challenges Faced

- Docker access inside Jenkins  
- Permission issues  
- Token authentication errors  
- Git conflicts  

---

## 🔐 Best Practices

- Never hardcode secrets  
- Use Jenkins credentials  
- Integrate SAST early  
- Enforce Quality Gates  

---

## 🚀 Future Enhancements

- Add OWASP ZAP (DAST)  
- Add Trivy (Container Security)  
- Kubernetes Deployment  

---

## 🚀 Final Thought

Security starts with code. Shift left, automate, and build secure pipelines.
