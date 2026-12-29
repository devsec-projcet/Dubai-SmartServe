# Trivy Alpine v2 Investigation

## Image
- Name: dubai-smartserve:alpine-v2
- Base image: python:3.13-alpine
- Alpine version: 3.25.1

## Scan Results
- HIGH findings: 1
- CRITICAL findings: 0
- Original Alpine HIGH findings: 5
- Reduction in HIGH findings: 80%

## Remaining Finding
- Package: setuptools
- Reported version: 70.3.0
- CVE: CVE-2025-47273
- Severity: HIGH
- Fixed version: 78.1.1

## Investigation Evidence
1. Standalone setuptools is not installed.
2. Setuptools distribution metadata is unavailable.
3. The setuptools 70.3.0 entry exists in pip's bundled bom.cdx.json.
4. pip._vendor.pkg_resources is present.
5. The PackageIndex class is not exposed by the vendored module.

## Assessment
The Trivy finding appears to originate from pip's bundled SBOM
rather than an installed standalone setuptools distribution.

The available checks do not establish that all potentially
vulnerable code is absent. Therefore, the finding remains
documented as unresolved and is not suppressed.

## Remediation Status
- Alpine OS package vulnerabilities: updated in Dockerfile.
- Remaining setuptools finding: under investigation.
- No vulnerability suppression applied.
