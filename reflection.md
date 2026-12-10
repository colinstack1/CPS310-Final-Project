# CPS 310 Final Project — Final Reflection

## 1. Project Summary

Which three features did you choose?

What does each feature do in your final project?

**Response:**

I chose three features to make the Recipe & Meal Planner more useful.

- **Recipe Management – Search by Ingredient:** Allows users to search for recipes that contain a specific ingredient. It supports partial matches, different capitalization, and empty searches.
- **Meal Planning – Random Meal Suggestion:** Allows users to receive a randomly selected recipe from the available collection. It displays the recipe details and handles situations where there are no recipes available.
- **Grocery / Calculations – Scale Recipes by Servings:** Allows users to select a recipe and change the number of servings. The application automatically adjusts the ingredient quantities based on the new serving amount.

All three features were implemented and added to the application's menu. They also have automated tests to verify that they work correctly.

## 2. Feature Challenge

Which feature was the most difficult to implement?

What specifically made it challenging?

**Response:**

Scale Recipes by Servings was the most difficult feature to implement.

It required more than simply multiplying ingredient amounts. I needed to make sure the calculations worked when increasing or decreasing servings and when dealing with fractional ingredient quantities.

I also needed to handle invalid inputs, such as zero servings, negative numbers, and non-integer values. Another important part was making sure the original recipe was not changed when creating a scaled version.

I added validation and automated tests to make sure these situations were handled correctly.

## 3. Git Workflow

Identify one branch and one pull request that best represent your development process.

What work happened there, and why did you separate that work from `main`?

**Response:**

The `feature/scale-recipes` branch and Pull Request #6 best represent my development process.

On this branch, I implemented the recipe scaling feature, connected it to the application menu, added automated tests, and updated the README.

I kept this work separate from the main branch so I could make changes and test the feature without affecting the existing application.

After completing the implementation and verifying that the tests passed, I pushed the branch to GitHub and submitted a pull request for review and merging.

This helped me understand why developers use separate branches when working on new features.

## 4. Commit Quality

Identify one commit from your history that you think is especially good.

What makes it a useful commit?

**Response:**

One meaningful commit was `6558b6e`, titled "Add Docker support and container documentation."

This commit added the Dockerfile, .dockerignore file, and updated README documentation.

I think this was a useful commit because it kept all the changes related to Docker together. It also made it easier to understand what was added and why.

After creating the Docker setup, I built the image and ran all 25 automated tests inside the container to make sure everything worked.

## 5. Testing Confidence

Which test gives you the most confidence in your project?

Why?

**Response:**

One test that gives me confidence is `test_scale_recipe_does_not_modify_original`.

This test checks that scaling a recipe does not change the original recipe data.

I think this is important because users should be able to adjust a recipe without permanently changing the original ingredient amounts.

I also have tests for increasing servings, decreasing servings, fractional quantities, and invalid inputs.

Having these tests makes me more confident that the scaling feature works in different situations and does not accidentally change other recipe information.

## 6. Testing Curveball

Your entire test suite passes, but a user reports that one of your features is broken.

How could both things be true?

**Response:**

This could happen because automated tests only check the situations that were included when the tests were written.

A feature might work correctly for the test examples but still have problems with other inputs or situations that were not tested.

For example, my ingredient search tests check partial matches, capitalization, empty searches, and searches with no results. However, there could still be an unusual recipe format that causes a problem.

This is why passing tests does not guarantee that an application is completely free of bugs. It is also important to manually test the application and consider situations that the automated tests might not cover.

## 7. Regression

Describe one bug, mistake, or unintended behavior that your tests caught during development.

What test exposed it?

**Response:**

One issue I wanted to make sure my application handled correctly was invalid ingredient quantities when scaling recipes.

For example, an ingredient should not have a negative quantity. I added a test called `test_scale_recipe_rejects_invalid_ingredient_quantity` that changes the chicken breast quantity to -1 and checks that the application rejects it.

The test passed, confirming that the application correctly handles this situation.

Although this was more of an edge case than a bug I encountered, it helped me make the scaling feature more reliable and prevent incorrect calculations.

## 8. Docker

What problem does your Docker setup solve that `requirements.txt` alone does not?

**Response:**

The requirements.txt file tells Python which packages need to be installed for the application.

Docker does more than that. It creates a container with a specific Python environment and includes the application files and dependencies needed to run the project.

This makes it easier for another developer to run the application in a consistent environment without having to manually configure everything on their computer.

I created a Dockerfile and .dockerignore file, built the image successfully, and verified that all 25 tests passed inside the container.

## 9. Docker Curveball

Your project works correctly on your computer but fails inside Docker.

What are two things you would investigate first, and why?

**Response:**

The first thing I would check is whether all the required files are being copied into the Docker image. For example, the application needs access to app.py, recipe_utils.py, recipes.json, and config.json. If one of these files is missing, the application might not work correctly.

The second thing I would check is whether the dependencies and Python version are configured correctly. Docker might be using a different environment than my computer, which could cause problems if something is missing or configured incorrectly.

I would also check the Docker build output and error messages to help identify the problem.

## 10. Continuous Integration

Explain what happens from the moment you push a commit to GitHub until your GitHub Actions workflow finishes.

**Response:**

When I push a commit to GitHub, GitHub Actions automatically starts the testing workflow that I created.

The workflow checks out the repository, sets up Python 3.13, installs the dependencies from requirements.txt, and runs the pytest test suite.

After the tests finish, GitHub Actions reports whether the workflow passed or failed.

If all the tests pass, the workflow receives a successful result. If a test fails, GitHub reports the failure so I can investigate and fix the problem.

This allows me to automatically check my code whenever I make changes instead of relying only on running tests manually.

## 11. CI Curveball

What does a green CI result prove about your project?

What does it not prove?

**Response:**

A green CI result proves that the automated tests completed successfully in the GitHub Actions environment.

It gives me confidence that the code passed the tests that were included in the workflow.

However, it does not prove that the application is completely free of bugs. The tests might not cover every possible situation, and there could still be problems that only happen when someone uses the application differently.

This is why I think both automated testing and manually checking the application are important.

## 12. AI-Assisted Development

Describe one AI suggestion you accepted or adapted during the project.

How did you verify that the suggestion was appropriate?

**Response:**

I primarily used ChatGPT throughout this project to help me understand code, plan features, write tests, and troubleshoot problems.

One example was when I implemented the Scale Recipes by Servings feature. ChatGPT helped me understand how to adjust ingredient amounts based on the original and desired serving sizes.

It also helped me consider situations such as invalid serving numbers and fractional ingredient amounts.

I reviewed the suggested code, added automated tests, and manually tried the feature in my application. For example, I tested increasing Chicken Alfredo from four servings to eight servings to make sure the ingredient amounts doubled correctly.

I also ran the complete test suite and verified that all 25 tests passed.

This helped me understand that AI can be useful during development, but I still need to understand and test the code myself.

## 13. AI Judgment

Describe one AI suggestion that you rejected, changed significantly, or would not trust without further verification.

Why?

**Response:**

One thing I learned was that I should not automatically assume everything ChatGPT suggests is correct.

For example, when working on my README, some of the initial information ChatGPT provided was outdated or did not match the current state of my project.

I checked the documentation against my actual code, test results, and GitHub repository before making changes.

I corrected the information so that the README accurately described the completed features and project setup.

This taught me that AI is a helpful tool, but I am still responsible for making sure the final work is correct.

## 14. Security & Privacy

Identify one security or privacy risk you checked for in your project.

What did you do to reduce that risk?

**Response:**

One security concern I checked for was accidentally including passwords, private keys, or other sensitive information in my GitHub repository.

I expanded my .gitignore file to prevent files such as environment variables, private keys, and unnecessary local files from being committed.

I also reviewed my configuration file and searched the repository for common words associated with passwords and secrets.

I did not find any actual credentials in the files I reviewed.

This helped me understand why it is important to check what gets uploaded to GitHub and keep sensitive information out of a repository.

## 15. Professional Handoff

Imagine another developer clones your repository tomorrow and you are unavailable to help them.

What parts of your repository would help them understand, run, test, and continue the project?

**Response:**

If another developer needed to continue my project, I would want them to be able to understand and run it without needing my help.

I updated the README with instructions for installing dependencies, starting the application, and running the tests.

I also included instructions for building and running the Docker container.

The repository contains the application code, recipe data, configuration file, automated tests, Docker files, and GitHub Actions workflow.

These files would help another developer understand how the application works, test it, and make future changes.

## 16. Final Self-Assessment

What part of the project are you most proud of?

If you had one additional week, what would you improve first and why?

**Response:**

I am most proud of completing all three features and getting the application working with 25 passing tests.

I also learned how to use GitHub Issues, branches, commits, and pull requests to organize my work. Setting up Docker and GitHub Actions helped me understand more of the development process beyond just writing Python code.

If I had another week, I would spend more time improving input validation and making the application easier to use. I would especially like to improve how the application handles incomplete or incorrectly formatted recipe information.

Overall, this project helped me become more comfortable with Python development and understand how different tools work together throughout a software project.