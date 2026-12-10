# CPS 310 Final Project — Final Reflection

## 1. Feature Selection

**Recipe Management:** Search by Ingredient

**Meal Planning:** Random Meal Suggestion

**Grocery / Calculations:** Scale Recipes by Servings

**Response:**

I chose these three features because they make the Recipe & Meal Planner more useful and practical. Searching by ingredient allows users to find recipes based on ingredients they already have. Random meal suggestions help users decide what to make when they are unsure. Scaling recipes by servings allows users to adjust ingredient quantities based on how many people they are cooking for.

I chose these features because they could be developed and tested independently while contributing to the overall functionality of the application.

All three selected features were successfully implemented and integrated into the application.

## 2. Current Progress

**Response:**

I completed all three selected features:

- **Search by Ingredient:** Allows users to find recipes containing a specific ingredient. Supports partial matches, case-insensitive searches, and handles empty searches and searches with no results.
- **Random Meal Suggestion:** Randomly selects a recipe from the available collection and displays its details. Handles empty collections and individual recipes.
- **Scale Recipes by Servings:** Adjusts ingredient quantities based on the desired number of servings. Handles fractional quantities and invalid serving inputs.

Beyond the selected features, I also improved the overall development process by implementing Docker support, configuring GitHub Actions for automated testing, expanding the project's Git ignore rules, and reviewing the repository for security and privacy concerns.

All 25 automated tests pass, and the project has been successfully merged into the main branch.

## 3. Most Difficult Feature

**Response:**

Scale Recipes by Servings was one of the more challenging features because it required more than simply multiplying ingredient quantities.

I needed to account for different serving amounts, fractional ingredient quantities, and invalid inputs such as zero, negative numbers, and non-integer serving values.

I also needed to make sure the original recipe data was not modified when scaling a recipe. I addressed these situations by implementing validation and adding automated tests for the different scenarios.

This helped me better understand the importance of handling edge cases and protecting the original data when modifying information.

## 4. GitHub Issues

**Response:**

I created the following GitHub Issues to organize the three main project features:

- Issue #1: Implement Search by Ingredient
- Issue #2: Implement Random Meal Suggestion
- Issue #3: Implement Recipe Scaling by Servings

I used these issues to break the project into manageable tasks and track the implementation of each feature.

I also used separate feature branches and pull requests to organize additional development work, including Docker support, GitHub Actions, and security improvements.

This workflow helped me keep development organized and maintain a stable main branch.

## 5. Branch / Pull Request

**Response:**

The project used separate feature branches and pull requests throughout development.

Some examples include:

- Pull Request #4: Search by Ingredient
- Pull Request #5: Random Meal Suggestion
- Pull Request #7: Docker Support and Container Documentation
- Pull Request #8: GitHub Actions Automated Testing
- Pull Request #9: Security and Privacy Improvements

Each branch allowed me to work on a specific improvement without directly changing the main branch.

I tested the changes before submitting pull requests and reviewed the results before merging them.

This helped me understand how feature branches, commits, pull requests, and automated checks work together in a development workflow.

## 6. Meaningful Commit

**Response:**

One meaningful commit was `6558b6e`, titled "Add Docker support and container documentation."

This commit introduced the Dockerfile, .dockerignore file, and updated README documentation.

These changes allowed the application to be built and run inside a Docker container. I also verified that all 25 automated tests passed inside the container.

Another meaningful commit was `d13d3ef`, which introduced the GitHub Actions workflow for automated testing.

These commits demonstrate how I used smaller, focused changes to add development tools and improve the overall project.

## 7. Testing

**Response:**

I started with seven existing pytest tests and expanded the test suite to 25 tests.

The tests cover:

**Search by Ingredient:**
- Finding matching ingredients
- Partial ingredient matching
- Case-insensitive matching
- No matching results
- Empty searches
- Whitespace handling

**Random Meal Suggestion:**
- Returning a valid recipe
- Handling an empty collection
- Handling a collection with one recipe
- Preserving the original recipe collection

**Scale Recipes by Servings:**
- Doubling ingredient quantities
- Reducing ingredient quantities
- Handling fractional quantities
- Preserving the original recipe
- Rejecting zero servings
- Rejecting negative servings
- Rejecting non-integer servings
- Handling invalid ingredient quantities

All 25 tests passed during final local verification.

I also verified that the tests passed inside Docker and through the GitHub Actions continuous integration workflow.

## 8. Bug or Mistake

**Response:**

One mistake I encountered during development was using the wrong GitHub repository URL when connecting my local repository to GitHub.

I discovered the problem when I attempted to push my initial commit and received a "Repository not found" error.

I checked the correct repository URL and used `git remote set-url origin` to update the connection. After correcting the URL, I successfully pushed my code.

Another important learning experience was configuring GitHub Actions. I needed to make sure the workflow used the correct Python version, installed the required dependencies, and executed the pytest suite automatically.

These experiences taught me the importance of troubleshooting errors systematically and verifying development configurations.

## 9. Current Code Quality

**Response:**

Throughout the project, I made several improvements to code quality, reliability, and security.

I expanded the automated test suite to cover normal functionality and edge cases. I also implemented Docker to make the application easier to run in a consistent environment.

GitHub Actions was added to automatically run the test suite when changes are pushed or pull requests target the main branch.

I also expanded the .gitignore file to exclude virtual environments, Python cache files, coverage reports, environment variable files, private keys, and editor-specific files.

As part of the security review, I inspected config.json, reviewed tracked repository files, and searched for common credential patterns. No actual credentials were identified in the search.

One area I would continue improving is input and data validation. Additional validation for incomplete or incorrectly formatted recipe data would make the application more reliable.

## 10. Final Project Completion

**Response:**

All planned project features and development improvements have been completed.

The final project includes:

- Three completed application features.
- 25 passing automated pytest tests.
- GitHub Issues and feature branches for organizing development.
- Pull requests for reviewing and merging changes.
- Docker support with a Dockerfile and .dockerignore.
- GitHub Actions for automated testing.
- Expanded Git ignore rules and security improvements.
- Updated README documentation.

The application was successfully tested locally, inside a Docker container, and through GitHub Actions.

This project helped me develop a better understanding of Python testing, Git and GitHub workflows, Docker containers, continuous integration, and software security.

One of my biggest takeaways was learning how individual development tools work together to create a more organized, reliable, and maintainable software project.