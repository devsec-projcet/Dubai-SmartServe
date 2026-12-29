# Trivy Setuptools Finding Investigation

## 1. Finding

- CVE: CVE-2025-47273
- Severity: HIGH
- Reported package: setuptools
- Reported version: 70.3.0
- Fixed version: 78.1.1
- Scanner: Trivy
- Image: dubai-smartserve:v4

## 2. Official Advisory

The official CVE record identifies a path traversal vulnerability
in setuptools PackageIndex.download.

The affected source file is:
setuptools/package_index.py

Versions before 78.1.1 are affected.
Version 78.1.1 fixes the vulnerability.

Reference:
https://www.cve.org/CVERecord?id=CVE-2025-47273

## 3. Investigation Evidence

Checks performed against dubai-smartserve:v4:

1. importlib.metadata could not find setuptools distribution metadata.
2. importlib.util.find_spec('setuptools') returned None.
3. pip show setuptools reported the package was not found.
4. pip list did not show setuptools as an installed distribution.
5. No setuptools-*.dist-info directory was found.
6. Trivy-generated SBOM reported setuptools 70.3.0.
7. Pip's bundled SBOM contained a setuptools 70.3.0 component.
8. pip._vendor.pkg_resources exists inside the image.
9. Searches of the vendored pkg_resources source found no PackageIndex reference.
10. package_index.py and package_index.pyc were not found under:
    /usr/local/lib/python3.13/site-packages
11. package_index.py and package_index.pyc were not found under:
    /usr/local

## 4. SBOM Investigation

Pip's bundled SBOM is located at:

/usr/local/lib/python3.13/site-packages/pip/_vendor/bom.cdx.json

It lists setuptools 70.3.0 among 19 components.

Trivy identifies the setuptools finding as an SBOM-analyzed package.
The package record has no installed file path.

The evidence suggests that Trivy is detecting a component recorded
in pip's bundled SBOM rather than an independently installed
setuptools distribution.

## 5. Assessment

The official advisory identifies the vulnerable functionality as
PackageIndex.download in setuptools/package_index.py.

The investigation did not find this source file in the image's
/usr/local Python installation.

The vendored pkg_resources module is present, but the investigated
source file does not contain a PackageIndex reference.

The finding is suspected to originate from pip's bundled SBOM
inventory. This is not a confirmed false positive. The finding
remains unresolved and unsuppressed pending further validation.

## 6. Limitations

- Absence of the named source file does not prove that every possible
  copy of vulnerable code is absent from every image layer.
- The investigation does not establish that all pip vendored
  components are free from vulnerabilities.
- The Trivy finding remains visible in the original scan.
- The image must not be described as vulnerability-free.

## 7. Decision

- Record the finding as a suspected SBOM inventory issue, not a confirmed false positive.
- Do not silently suppress the finding.
- Do not add a blanket exception for pip's bundled SBOM.
- Preserve the original Trivy scan report.
- Rebuild and rescan the image after the investigation is documented.
- Reassess if the image or its dependencies change.


## 8. Final Trivy v4 Scan

A fresh, unfiltered vulnerability scan was performed against
dubai-smartserve:v4.

Results:

- Total HIGH findings: 54
- Total CRITICAL findings: 0
- Debian 13.8 OS findings: 53
- Python package findings: 1
- Python finding: setuptools 70.3.0
- CVE: CVE-2025-47273
- Reported fixed version: 78.1.1

The setuptools finding remains present in the unfiltered scan.
It has not been suppressed or excluded.

The finding is suspected to originate from SBOM inventory based on
the investigation evidence, but this is not a confirmed false positive.

The 53 Debian OS findings are separate remediation items
and require independent investigation.

Final scan report:
backend/security/reports/trivy-v4-final.json

## 9. Current Security Status

The image must not be described as vulnerability-free.

The setuptools finding requires cautious documentation.
The Debian OS findings require separate package-level review.

## Additional Trivy JSON Investigation

- Trivy identifies the package as setuptools@70.3.0.
- Package URL: pkg:pypi/setuptools@70.3.0.
- BOM reference matches pip's bundled SBOM entry.
- Trivy reports the finding under the Python package scanner.
- The standalone setuptools module and distribution metadata
  are absent from both tested images.
- Trivy warns that third-party SBOMs may lead to inaccurate
  vulnerability detection.

### Final Assessment

Evidence strongly suggests that the finding originates from
pip's bundled third-party SBOM inventory.

This does not conclusively establish that all vulnerable
code is absent from the image.

The finding remains unresolved and is not suppressed.
