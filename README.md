# 🚀 DevSecOps Pipeline: SAST + DAST + Container Security

![DevSecOps](https://img.shields.io/badge/DevSecOps-Pipeline-blue)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Jenkins](https://img.shields.io/badge/Jenkins-Automation-red)
![Security](https://img.shields.io/badge/SAST%20%7C%20DAST%20%7C%20Trivy-green)

---

## 🧠 Overview

This project demonstrates a **production-style DevSecOps pipeline** integrating:

- 🔐 **SAST** – SonarQube (Static Code Analysis)
- 🛡️ **DAST** – OWASP ZAP (Runtime Security Testing)
- 🔍 **Container Security** – Trivy (Image Vulnerability Scan)
- ⚙️ **CI/CD** – Jenkins
- 🐳 **Containerization** – Docker

---

## 📖 Full Practical Article

👉 https://medium.com/p/459f95331efc?postPublishedType=initial

---

## 🎯 Objectives

- Shift security left in the SDLC  
- Automate vulnerability detection  
- Build a complete DevSecOps CI/CD pipeline  
- Demonstrate real-world security integration  

---

## 🏗️ Architecture

```
Developer → Jenkins → SAST → Build → Trivy → Deploy → DAST → Report
```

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
├── reports/
│   └── zap-report.html
│
└── README.md
```

---

## ⚙️ Prerequisites

- Docker installed
- Jenkins (Docker-based)
- SonarQube running locally
- Basic knowledge of CI/CD

---

## 🚀 Setup Guide

---

### 🔹 Run SonarQube

```bash
docker run -d -p 9000:9000 sonarqube:community
```

👉 Access: http://localhost:9000  
Default: admin / admin  

---

### 🔐 Generate Token

SonarQube → My Account → Security → Generate Token

---

### 🔹 Run Jenkins (Docker-enabled)

```bash
docker run -d   --name jenkins   -p 8080:8080   -p 50000:50000   -u root   -v //var/run/docker.sock:/var/run/docker.sock   -v jenkins_home:/var/jenkins_home   jenkins-docker
```

---

### 🔐 Add Credentials

Jenkins → Manage Jenkins → Credentials → Global  

- Kind: Secret Text  
- ID: sonar-token  
- Secret: (your Sonar token)

---

## 🧪 Sample Vulnerable Application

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

## 🐳 Build Application

```bash
docker build -t devsecops-app -f docker/Dockerfile .
```

```bash
docker run -d -p 5000:5000 devsecops-app
```

👉 Access: http://localhost:5000

---

## ⚙️ Jenkins Pipeline

```groovy
pipeline {
    agent any

    stages {

        stage('SAST - SonarQube') {
            steps {
                withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                    sh '''
                    docker run --rm                       -e SONAR_HOST_URL=http://host.docker.internal:9000                       -e SONAR_TOKEN=$SONAR_TOKEN                       -v "$PWD":/usr/src                       sonarsource/sonar-scanner-cli                       -Dsonar.projectKey=devsecops-pipeline                       -Dsonar.sources=.
                    '''
                }
            }
        }

        stage('Build Image') {
            steps {
                sh 'docker build -t devsecops-app .'
            }
        }

        stage('Trivy Scan') {
            steps {
                sh '''
                docker run --rm                   -v /var/run/docker.sock:/var/run/docker.sock                   aquasec/trivy image devsecops-app
                '''
            }
        }

        stage('Run App') {
            steps {
                sh 'docker run -d -p 5000:5000 --name devsecops-app devsecops-app || true'
            }
        }

        stage('DAST - OWASP ZAP') {
            steps {
                sh '''
                docker run --rm                   -v "$PWD":/zap/wrk                   owasp/zap2docker-stable                   zap-baseline.py                   -t http://host.docker.internal:5000                   -r zap-report.html
                '''
            }
        }
    }
}
```

---

## 📊 Results

### 🔐 SAST (SonarQube)
- Code vulnerabilities detected  
- Quality Gate enforced  

### 🔍 Trivy
- OS & package vulnerabilities  
- CVE severity classification  

### 🛡️ DAST (OWASP ZAP)
- Runtime security issues  
- Web attack simulation  

---

## ⚠️ Challenges Faced

- Docker access inside Jenkins  
- Permission issues with socket  
- Git merge conflicts  
- Token authentication errors  

---

## 🔐 Best Practices

- Never hardcode secrets  
- Use CI/CD security gates  
- Scan early (Shift Left)  
- Combine SAST + DAST + SCA  

---

## 🚀 Future Enhancements

- Kubernetes deployment  
- GitHub Actions CI/CD  
- Slack alerts  
- Security dashboards  

---

## 👨‍💻 Author

**Jobanjit Singh** 🚀  
DevOps | Cloud | Security  

---

## ⭐ Support

If you found this useful:

⭐ Star this repo  
🔗 Share with your network  

---

## 🚀 Final Thought

Security is not a step — it's a continuous pipeline.
