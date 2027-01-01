# SecureML

![CI](https://github.com/asearer/SecureML/actions/workflows/python-ci.yml/badge.svg)
![Python Version](https://img.shields.io/badge/python-3.11-blue.svg)
![Docker Pulls](https://img.shields.io/badge/docker-ready-brightgreen.svg)
![Pytest Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen.svg)

**SecureML** evaluates AI model robustness, security, and privacy against adversarial attacks.  
Industry-standard practices: testing, modular design, Docker deployment, CI/CD, and interactive dashboards.

---

## Features

- Evaluate model robustness under adversarial attacks
- Apply privacy-preserving noise to data
- Interactive Streamlit dashboard with charts
- Reusable modules (`adversarial.py`, `privacy.py`, `helpers.py`, `charts.py`)
- Automated Pytest suite
- Dockerized for easy deployment
- CI/CD with GitHub Actions

---

## Installation & Running

### Docker
```bash
git clone <repo-url>
cd SecureML
docker build -t secureml .
docker run -p 8501:8501 secureml
````

* Access dashboard at `http://localhost:8501`

### Local Python

```bash
git clone <repo-url>
cd SecureML
pip install -r requirements.txt
python src/models/example_model.py
streamlit run dashboard/app.py
```

---

## Usage

* Adjust adversarial epsilon to test robustness
* Adjust privacy epsilon for differential privacy simulation
* Interactive charts for accuracy under different tests
* Expand raw dataset for inspection

---

## Testing

```bash
pytest
```

* Tests include:

  * Model training and loading
  * Adversarial attack evaluation
  * Privacy noise evaluation
  * Dashboard smoke tests

---

## CI/CD

* GitHub Actions workflow automates:

  * Python setup
  * Linting (PEP8)
  * Running all tests
  * Docker build

