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
```

---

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
```

---

## 📊 Results

- Vulnerabilities detected
- Quality Gate enforced

---

## 🔐 Best Practices

- Use credentials (never hardcode secrets)
- Integrate SAST early
- Combine SAST + DAST + SCA

---

