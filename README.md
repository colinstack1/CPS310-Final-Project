# CPS 310 Final Project
# Recipe & Meal Planner

## Project Overview

The Recipe & Meal Planner is a Python-based application developed for the CPS 310 final project.

The application allows users to browse recipes, search for recipes by name or ingredient, filter recipes by category, receive random meal suggestions, and scale recipes based on serving sizes.

Recipe information and application configuration are stored in JSON files. The application uses a command-line interface and includes automated tests using pytest.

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
cps310-recipe-meal-planner-starter/
│
├── .github/
│   └── workflows/          # GitHub Actions workflows (planned)
│
├── app.py                  # Main application and menu
├── recipe_utils.py         # Recipe utility functions
├── recipes.json            # Recipe collection
├── config.json             # Application configuration
├── test_recipe_utils.py    # Automated pytest tests
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker image configuration
├── .dockerignore           # Files excluded from Docker builds
├── .gitignore              # Files excluded from Git
├── README.md               # Project documentation
└── reflection.md           # Project reflection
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

### Current Test Coverage

The project currently contains 25 automated tests:

| Test Category | Number of Tests |
|---|---:|
| Original starter functionality | 7 |
| Ingredient search | 6 |
| Random meal suggestion | 4 |
| Recipe scaling | 8 |
| **Total** | **25** |

Tests verify normal functionality, partial and case-insensitive searches, empty results, random selection, serving calculations, fractional quantities, invalid inputs, and preservation of original recipe data.

All 25 tests have successfully passed locally and inside the Docker container.

## Docker

The application can also be built and executed inside a Docker container.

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

The Docker image uses Python 3.13 and installs project dependencies from `requirements.txt`.

The `.dockerignore` file excludes unnecessary files, including virtual environments, Git metadata, and Python cache files.

## Git and GitHub Development Workflow

The project uses Git and GitHub to organize and track development.

The development process includes:

1. Planning features using GitHub Issues.
2. Creating separate feature branches.
3. Implementing functionality.
4. Writing and running automated tests.
5. Reviewing changes through pull requests.
6. Merging completed features into the main branch.

### Completed Feature Pull Requests

- Pull Request #4 — Search by Ingredient
- Pull Request #5 — Random Meal Suggestion
- Pull Request #6 — Scale Recipes by Servings

The main branch contains all three completed project features.

## Project Security and Maintenance

The project uses a `.gitignore` file to exclude unnecessary local files, including:

- Python virtual environments.
- Python cache files.
- pytest cache files.

The Docker configuration also excludes unnecessary development files from the container build context.

Additional security and privacy considerations will be reviewed as part of final project verification.

## Remaining Final Project Work

- Complete and verify the Docker implementation.
- Configure continuous integration using GitHub Actions.
- Verify automated tests run through GitHub Actions.
- Complete security and privacy reviews.
- Perform final application and regression testing.
- Complete the final project reflection.

## Repository

GitHub Repository:

https://github.com/colinstack1/CPS310-Final-Project

---

**Course:** CPS 310

**Project:** Recipe & Meal Planner

**Language:** Python

**Testing Framework:** pytest

**Containerization:** Docker

**Version Control:** Git and GitHub