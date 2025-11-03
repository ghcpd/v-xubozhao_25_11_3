# Dependency Version Diff

| Package        | Before | After   | Notes |
| -------------- | ------ | ------- | ----- |
| Flask          | 1.0.2  | 2.3.3   | 1.0.2 depends on Werkzeug <1.0 and breaks on Python ≥3.10; 2.3.x removes known request handling bugs and supports async tooling. |
| requests       | 2.19.1 | 2.32.3  | Older release impacted by CVE-2018-18074 and pins insecure urllib3; latest keeps compatibility with `urllib3` 2.x and Python 3.10+. |
| pandas         | 0.24.2 | 2.2.2   | 0.24.2 only supports Python ≤3.7 and requires `numpy` <1.17; upgraded for modern Python ABI and performance improvements. |
| numpy          | 1.15.0 | 1.26.4  | Wheels unavailable for Python ≥3.9; upgrade delivers binary wheels for modern Python and numerous stability fixes. |
| scikit-learn   | 0.20.0 | 1.4.2   | 0.20 wheels incompatible with Python 3.10; upgrade aligns with numpy 1.26 and drops legacy dependencies. |
| Jinja2         | 2.10   | 3.1.4   | 2.10 vulnerable to CVE-2019-10906 (sandbox escape); upgrade bundles MarkupSafe ≥2.1. |
| urllib3        | 1.24.1 | 2.2.1   | 1.24.1 impacted by CVE-2019-11324; upgrade provides TLS 1.3 and IPv6 fixes. |
| SQLAlchemy     | 1.2.7  | 2.0.32  | 1.2 lacks Python 3.10 wheels and misses critical bugfixes delivered in 1.4+/2.0; upgrade unlocks modern engine/ORM APIs with typing. |
| pytest (new)   | —      | 8.2.1   | Added lightweight test-runner to automate dependency validation. |

> ℹ️ All upgraded packages are compatible with Python 3.10+ and retain binary wheel availability on Windows, macOS, and Linux environments.
