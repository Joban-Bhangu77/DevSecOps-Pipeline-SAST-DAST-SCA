#!/bin/bash

# Software Composition Analysis (SCA)
echo "Starting OWASP Dependency Check..."

dependency-check.sh --project "DevSecOps-SCA" --scan . --format "HTML" --out reports/

echo "SCA Scan Completed"
