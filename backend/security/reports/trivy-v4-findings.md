# Dubai SmartServe – Trivy Security Findings

## Scan Information
- Image: dubai-smartserve:v4
- Base image: python:3.13-slim
- OS: Debian 13.8
- Scanner: Trivy 0.77.0
- Scan date: 2026-12-25
- Scan scope: HIGH and CRITICAL vulnerabilities

## Scan Summary
- Debian OS: 53 HIGH, 0 CRITICAL
- Python packages: 1 HIGH, 0 CRITICAL
- Secrets: Not reported in the scan summary (not scanned)

## 1. Debian OS Findings
Trivy identified 53 HIGH OS vulnerability findings.

Affected package examples:
- util-linux
- glibc
- sqlite
- ncurses
- systemd
- dpkg

APT repository checks showed no available package upgrades for the checked packages at scan time.

The findings remain open for monitoring. Rebuild the image when updated base-image packages or security fixes become available.

## 2. Python setuptools Finding
Trivy reported:
- Package: setuptools
- Reported version: 70.3.0
- CVE: CVE-2025-47273
- Severity: HIGH
- Reported fixed version: 78.1.1

Investigation:
- pip's bundled SBOM lists setuptools 70.3.0.
- importlib.util.find_spec('setuptools') returned None.
- importlib.metadata could not find an installed setuptools distribution.

Assessment:
The finding appears to originate from stale or inaccurate SBOM metadata. It is documented as an investigated scanner discrepancy, not silently suppressed.

## 3. Existing Container Hardening
- Application runs as a non-root user.
- Docker image uses a slim Python base image.
- .dockerignore excludes virtual environments, Git data, tests and environment files.
- pip was upgraded to 26.3.1.
- Application dependencies are installed from requirements.txt.

## 4. Remediation and Monitoring Plan
1. Monitor Debian security updates.
2. Rebuild from an updated base image when fixes become available.
3. Re-run Trivy after every image rebuild.
4. Investigate SBOM discrepancies before suppressing findings.
5. Run a separate secret scan and retain its report.
6. Review HIGH and CRITICAL findings before release.

## 5. Current Security Status
The image has hardening measures in place, but the scan still reports HIGH vulnerabilities.

This image must not be described as vulnerability-free or fully security-cleared.
