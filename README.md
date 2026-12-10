# CPS 310 Final Project
## Recipe & Meal Planner

## Project Overview

The Recipe & Meal Planner is a Python-based application developed for the CPS 310 final project.

The application allows users to browse recipes, search for recipes by name or ingredient, filter recipes by category, receive random meal suggestions, and scale recipes based on serving sizes.

Recipe information and application configuration are stored in JSON files. The application uses a command-line interface and includes automated testing with pytest.

The project also incorporates Docker for containerization, GitHub Actions for continuous integration, and security and privacy practices to improve code quality and maintainability.

## Features

### 1. Recipe Management — Search by Ingredient

- Search for recipes containing a specific ingredient.
- Supports partial ingredient matches.
- Searches are case-insensitive.
- Handles empty searches and searches with no matching results.
- Available through application menu option 5.

GitHub Issue #1 | Pull Request #4

### 2. Meal Planning — Random Meal Suggestion

- Randomly selects a recipe from the available recipe collection.
- Displays the selected recipe and its details.
- Handles empty recipe collections.
- Does not modify the original recipe collection.
- Available through application menu option 6.

GitHub Issue #2 | Pull Request #5

### 3. Grocery / Calculations — Scale Recipes by Servings

- Allows users to select a recipe and enter a desired serving count.
- Automatically adjusts ingredient quantities proportionally.
- Supports increasing and decreasing serving sizes.
- Validates serving counts and ingredient quantities.
- Preserves the original recipe without modifying its data.
- Handles invalid serving counts and ingredient quantities.
- Available through application menu option 7.

GitHub Issue #3 | Pull Request #6

## Application Menu

The application provides the following menu options:

1. List all recipes
2. Search recipes by name
3. Filter recipes by category
4. View recipe details
5. Search recipes by ingredient
6. Random meal suggestion
7. Scale recipe by servings
8. Exit

## Project Structure

```text
CPS310-Final-Project/
│
├── .github/
│   └── workflows/
│       └── tests.yml          # GitHub Actions CI workflow
│
├── .dockerignore              # Files excluded from Docker builds
├── .gitignore                 # Files excluded from Git
├── Dockerfile                 # Docker image configuration
├── README.md                  # Project documentation
├── app.py                     # Main application and menu
├── config.json                # Application configuration
├── recipe_utils.py            # Recipe utility functions
├── recipes.json               # Recipe collection
├── reflection.md              # Final project reflection
├── requirements.txt           # Python dependencies
└── test_recipe_utils.py       # Automated pytest tests
```

## Requirements

- Python 3.13
- pip
- Git
- Docker Desktop (for container execution)

## Installation and Setup

### macOS

Clone the repository:

```bash
git clone https://github.com/colinstack1/CPS310-Final-Project.git
```

Navigate into the project:

```bash
cd CPS310-Final-Project
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Start the application:

```bash
python3 app.py
```

### Windows

Clone the repository:

```powershell
git clone https://github.com/colinstack1/CPS310-Final-Project.git
```

Navigate into the project:

```powershell
cd CPS310-Final-Project
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Start the application:

```powershell
python app.py
```

## Running Tests

The project uses pytest to verify application functionality.

Run the complete test suite:

```bash
python -m pytest -v
```

### Automated Test Results

The project contains 25 automated tests:

| Test Category | Number of Tests |
|---|---:|
| Original starter functionality | 7 |
| Ingredient search | 6 |
| Random meal suggestion | 4 |
| Recipe scaling | 8 |
| **Total** | **25** |

Tests verify normal functionality, partial and case-insensitive searches, empty results, random selection, serving calculations, fractional quantities, invalid inputs, and preservation of original recipe data.

**All 25 tests successfully passed:**
- Locally on macOS.
- Inside the Docker container.
- Through the GitHub Actions automated testing workflow.

## Docker

The application can be built and executed inside a Docker container to provide a consistent runtime environment.

### Build the Docker Image

```bash
docker build -t recipe-meal-planner .
```

### Run the Application

```bash
docker run -it --rm recipe-meal-planner
```

### Run Tests Inside Docker

```bash
docker run --rm recipe-meal-planner python -m pytest -v
```

The Docker image uses Python 3.13-slim and installs project dependencies from `requirements.txt`.

The `.dockerignore` file excludes unnecessary files from the Docker build context, including virtual environments, Git metadata, and Python cache files.

The Docker image was successfully built, and all 25 automated tests passed inside the container.

## Continuous Integration — GitHub Actions

The project uses GitHub Actions to automatically run the pytest test suite.

Workflow configuration:

```text
.github/workflows/tests.yml
```

The workflow:

- Uses Python 3.13.
- Installs project dependencies.
- Runs the automated pytest suite.
- Executes automatically when changes are pushed or pull requests target the main branch.

The workflow was successfully configured and verified through GitHub Actions.

All 25 automated tests passed in the final successful CI run.

Pull Request #8 — GitHub Actions Automated Testing

## Git and GitHub Development Workflow

The project uses Git and GitHub to organize and track development.

The development process includes:

1. Planning features using GitHub Issues.
2. Creating separate feature branches.
3. Implementing application functionality.
4. Writing and running automated tests.
5. Reviewing changes through pull requests.
6. Merging completed changes into the main branch.
7. Using GitHub Actions to verify changes automatically.

### Completed Feature Pull Requests

- Pull Request #4 — Search by Ingredient
- Pull Request #5 — Random Meal Suggestion
- Pull Request #6 — Scale Recipes by Servings
- Pull Request #7 — Docker Support and Container Documentation
- Pull Request #8 — GitHub Actions Automated Testing
- Pull Request #9 — Security and Privacy Improvements

All completed changes have been merged into the main branch.

## Security and Privacy

Several improvements were made to strengthen repository security and privacy practices.

These include:

- Expanded `.gitignore` rules to exclude Python virtual environments, cache files, coverage reports, and editor files.
- Added exclusions for environment variable files and private key files.
- Preserved the ability to commit a safe `.env.example` template.
- Reviewed `config.json` for sensitive information.
- Inspected tracked repository files.
- Searched tracked source files for common credential patterns.
- Confirmed that no actual credentials were identified in the search.

The `.dockerignore` file also prevents unnecessary development files and Git metadata from being included in Docker build contexts.

Pull Request #9 — Security and Privacy Improvements

## Final Project Verification

The final project was verified through several testing and development workflows.

| Verification | Result |
|---|---|
| Local pytest suite | 25 tests passed |
| Docker image build | Successful |
| Docker container execution | Successful |
| Docker pytest suite | 25 tests passed |
| GitHub Actions CI | Successful |
| Security and privacy review | Completed |
| Git working tree | Clean after final merge |

## Repository

GitHub Repository:

https://github.com/colinstack1/CPS310-Final-Project

---

**Course:** CPS 310

**Project:** Recipe & Meal Planner

**Language:** Python

**Testing Framework:** pytest

**Containerization:** Docker

**Continuous Integration:** GitHub Actions

**Version Control:** Git and GitHub