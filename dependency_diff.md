# Dependency Version Diff

| Package | Before | After | Notes |
|---------|--------|-------|-------|
| Flask | 1.0.2 | 2.3.3 | Addresses CVE-2018-1000656 and numerous bug fixes; Flask 2.x supports Python 3.10+ and bundles modern Werkzeug/Jinja stacks. |
| requests | 2.19.1 | 2.32.3 | Old release bundled with vulnerable urllib3/chardet; upgrade restores security fixes and Python 3.10 support. |
| pandas | 0.24.2 | 2.2.3 | Version 0.24 breaks on Python 3.10 type changes; 2.2.x adds pyarrow/nullable dtypes and critical bug fixes. |
| numpy | 1.15.0 | 2.1.3 | 1.15 fails to build on Python 3.10+; 2.1.x delivers SIMD improvements and ships official wheels for Python 3.13 on Windows. |
| scikit-learn | 0.20.0 | 1.5.2 | 0.20 depends on old numpy/scipy; 1.5.x supports Python 3.10 and includes optimized estimators with security patches for joblib usage. |
| jinja2 | 2.10 | 3.1.4 | 2.10 susceptible to template sandbox bypasses; 3.1.x is the supported stream for Flask 2.3 and Python 3.10. |
| urllib3 | 1.24.1 | 2.2.3 | 1.24 ships known HTTP request smuggling issues; 2.2.x enforces secure defaults and TLS updates. |
| SQLAlchemy | 1.2.7 | 2.0.44 | 1.2 lacks Python 3.10 wheels and misses numerous security/ORM fixes; 2.0.44 adds full Python 3.13 support and ORM stability updates. |

## Compatibility Notes
- All upgraded packages support Python 3.10–3.13 and provide prebuilt wheels for common platforms, avoiding legacy build toolchains.
- Flask 2.3 requires modern Werkzeug, its dependency pins resolve automatically when `pip` installs the updated stack.
- Pandas 2.2.3 requires `numpy>=1.22.4`; pinning `numpy==2.1.3` keeps the stack consistent with scikit-learn 1.5.2 using the latest binary wheels.
- SQLAlchemy 2.0 introduces new declarative APIs. Demo/test code exercises the 2.0-style session usage to confirm compatibility on Python 3.13.
