# RescueBite Development Log

## 2 December 2026 — Project Foundation

### Activities Completed

- Verified the development environment and required software installations.
- Cloned the RescueBite GitHub repository.
- Resolved the nested project directory issue.
- Configured personal Git identity for the project.
- Created the README.md and .gitignore files.
- Created the initial Git commit and pushed it to GitHub.
- Established the develop branch for ongoing development.
- Configured the React frontend using Vite and ESLint.
- Successfully performed frontend linting and production build checks.
- Created a controller-based ASP.NET Core .NET 10 Web API.
- Identified and addressed a high-severity Microsoft.OpenApi dependency vulnerability.
- Organised Sprint 0 tasks in Jira according to the planned project schedule.

### Challenges Encountered

- Nested Git repository directory.
- College Git identity configured instead of personal Git identity.
- High-severity vulnerability in Microsoft.OpenApi version 2.0.0.

### Solutions

- Reorganised the project directory while preserving Git metadata.
- Configured repository-specific personal Git identity.
- Updated Microsoft.OpenApi to version 2.7.5.

## 7 December 2026 — API Research and Swagger Configuration

### Activities Completed

- Verified the ASP.NET Core backend dependencies.
- Confirmed that the NuGet vulnerability check reported no vulnerable packages before installing Swagger UI.
- Studied REST APIs, HTTP methods, HTTP status codes and OpenAPI specifications.
- Installed and configured Swagger UI.
- Connected Swagger UI to the built-in ASP.NET Core OpenAPI document.
- Successfully accessed Swagger UI through the local development server.

### Technical Details

- Framework: ASP.NET Core .NET 10
- Microsoft.AspNetCore.OpenApi: 10.0.9
- Microsoft.OpenApi: 2.7.5
- OpenAPI specification: 3.1
- Backend URL: http://localhost:5222
- Swagger URL: http://localhost:5222/swagger/index.html

### Technical Decision

Swagger UI was selected for manual API testing because it provides interactive API documentation and integrates with the ASP.NET Core backend without requiring a separate testing application.

### Results

Swagger UI successfully displayed the default WeatherForecast endpoint, confirming that the interactive API documentation was accessible.

### Pending Activities

- Verify the security audit after Swagger UI installation.
- Execute and verify an API request using Swagger UI.
- Implement the RescueBite health-check endpoint.
- Establish frontend and backend communication.
- Commit backend implementation to GitHub.

### Initial API Testing

The default WeatherForecast endpoint was successfully tested using Swagger UI. A GET request was sent to http://localhost:5222/WeatherForecast, and the backend returned an HTTP 200 OK response containing JSON-formatted sample weather data.

This confirmed that the ASP.NET Core backend was operational and that Swagger UI could successfully execute HTTP requests and display server responses.

- Test case: API-TC-001
- Expected result: HTTP 200 OK
- Actual result: HTTP 200 OK
- Test status: Passed
- Evidence: 13-swagger-initial-api-test.png

### Implementation of the RescueBite Health API

**Jira reference:** SCRUM-10

The default WeatherForecast controller and model were removed from the ASP.NET Core Web API project. A custom HealthController was implemented to provide an application-specific health-check endpoint.

#### Implementation Details

- Created HealthController.cs inside the Controllers directory.
- Implemented a controller-based HTTP GET endpoint.
- Configured API routing using ASP.NET Core route attributes.
- Returned a structured JSON response containing application information, health status, a confirmation message and a UTC timestamp.
- Successfully tested the endpoint using Swagger UI.

#### Justification

A health-check endpoint was implemented before developing complex business functionalities to establish a reliable foundation for frontend and backend communication.

#### Results

The endpoint returned HTTP 200 OK and the expected JSON response.

Test case API-TC-002 passed successfully.

Evidence: 14-rescuebite-health-api-test.png.


### Frontend and Backend Integration — CORS Configuration

**Date:** 7 December 2026

**Jira reference:** SCRUM-11

#### Objective

Establish communication between the React frontend and ASP.NET Core backend using REST API requests.

#### Implementation

- Researched Cross-Origin Resource Sharing (CORS).
- Configured a named CORS policy called RescueBiteFrontend in Program.cs.
- Restricted permitted origins to http://localhost:5173.
- Configured permitted HTTP methods and request headers.
- Enabled the CORS policy in the development environment.
- Preserved the existing Swagger UI and OpenAPI configuration.
- Configured middleware ordering to apply CORS before authorization.

#### Justification

The frontend and backend operate on different local ports and are therefore considered different origins by the browser. CORS configuration is required to allow the React frontend to access backend API responses.

A restricted origin policy was selected instead of allowing all origins to reduce unnecessary cross-origin access.

#### Testing Status

- Backend build: Pending verification.
- Swagger regression test: Pending verification.
- Frontend and backend communication: Pending implementation.
- Integration testing: Pending.

## 7 December 2026 — Frontend and Backend Integration

**Jira Task:** SCRUM-11 — Establish frontend and backend communication

### Activities Completed

- Configured Cross-Origin Resource Sharing (CORS) in the ASP.NET Core backend.
- Configured the backend API URL using Vite environment variables.
- Implemented a reusable API service in the React frontend.
- Established communication using the Fetch API.
- Implemented loading, success and error states.
- Successfully retrieved and displayed the backend health response.
- Conducted positive and negative integration testing.
- Verified frontend error handling when the backend server was unavailable.

### Testing Results

Both positive and negative integration tests passed successfully.

### Learning Outcomes

- Understanding frontend and backend communication.
- Understanding CORS and cross-origin requests.
- Using environment variables for application configuration.
- Consuming REST API endpoints in React.
- Handling asynchronous requests and connection failures.
- Performing and documenting integration testing.

### Evidence

- [Successful integration test](../evidence/16-frontend-backend-integration-success.png)
- [Backend connection failure test](../evidence/17-frontend-backend-integration-failure.png)

### Next Steps

- Verify connection recovery after restarting the backend.
- Commit and push the integration changes to GitHub.
- Complete SCRUM-11 in Jira.
- Configure the MySQL database.

## 12 December 2026 — MySQL Database Configuration

### Objective

Configure the MySQL database for the RescueBite application and establish database connectivity with the ASP.NET Core backend.

### MySQL Environment Verification

The existing MySQL installation was verified before beginning database configuration.

Commands executed:

- `mysql --version`
- `brew services list`

Results:

- MySQL client version: 26.7.0
- Installation method: Homebrew
- System architecture: ARM64
- MySQL service status: Started

MySQL was already installed and running successfully. Therefore, no additional installation was required.

### Evidence

[MySQL Installation Verification](../evidence/18-mysql-installation-verification.png)

### Issue Encountered — MySQL Authentication Failure

An attempt was made to access the existing MySQL server using the root account.

Commands executed:

- `mysql -u root -p`
- `mysql -u root`

Error encountered:

`ERROR 1045 (28000): Access denied for user 'root'@'localhost' (using password: NO)`

The existing MySQL root password was unavailable, and passwordless authentication was unsuccessful.

### Proposed Solution

Reset the MySQL root password while preserving existing databases and configurations. Verify successful authentication before proceeding with RescueBite database creation.

### Evidence

[MySQL Authentication Error](../evidence/19-mysql-authentication-error.png)


## 12 December 2026 — MySQL Database Configuration

### Activities Completed

- Successfully pushed the frontend and backend integration changes to GitHub.
- Verified the existing MySQL installation and service availability.
- Resolved the MySQL authentication issue by resetting the root password without reinitializing the database.
- Created the `rescuebite` database using UTF-8 character encoding (`utf8mb4`) to support multilingual content.
- Created a dedicated database user, `rescuebite_user`, with permissions restricted to the RescueBite database.
- Successfully verified database authentication and TCP connectivity using the dedicated user.

### Technical Decisions

- Use a dedicated database account instead of the root account to improve application security.
- Use database-level permissions to isolate RescueBite from other databases.
- Store application database credentials securely outside the GitHub repository using .NET User Secrets (planned).

### Next Steps

- Configure MySQL connectivity within the ASP.NET Core backend.
- Implement and test a database connectivity endpoint using Swagger.

### Evidence

[MySQL Database Connection Success](../evidence/21-mysql-database-connection-success.png)

### Backend Database Configuration

- Installed MySql.EntityFrameworkCore 10.0.12 for database integration with ASP.NET Core .NET 10.
- Verified package compatibility and checked for known security vulnerabilities.
- Configured the database connection string using .NET User Secrets to prevent credentials from being committed to GitHub.
- Created ApplicationDbContext to manage database access using Entity Framework Core.
- Registered the database context in Program.cs through dependency injection.
- Successfully built the backend after database configuration.

Actual backend-to-database connectivity testing is pending.

### Backend Database Integration and Testing

- Extended the existing Health API to verify MySQL database connectivity.
- Implemented asynchronous database connectivity checking using Entity Framework Core.
- Implemented HTTP 503 error handling for database unavailability.
- Successfully tested backend-to-database communication using Swagger.
- Received HTTP 200 OK with the database status reported as Connected.

### Evidence

[Successful Backend Database Integration](../evidence/22-swagger-database-connection-success.png)

### Integration Verification

Following the MySQL database integration, the React frontend was tested again to ensure existing frontend and backend communication remained functional.

The frontend successfully displayed the backend connection status as Healthy. This confirmed successful communication across the React frontend, ASP.NET Core backend and MySQL database.

The core application architecture is now configured and ready for feature development.

## 12 December 2026 — Initial Landing Page Development

**Jira Task:** SCRUM-12 — Develop initial RescueBite landing page

### Activities Completed

- Reused the existing Figma customer landing page as the common public landing page for customers and food businesses.
- Implemented the landing page using React and CSS.
- Applied the RescueBite brand colours and typography.
- Developed the navigation bar, hero section, location and search bar, reusable food listing cards, How It Works section and food business banner.
- Implemented responsive layouts using CSS media queries.
- Tested navigation and desktop and mobile layouts.
- Executed ESLint and successfully generated a production build.

### Implementation Decisions

- Used reusable React components to improve maintainability.
- Used sample food listings until database-driven listings are implemented.
- Preserved the existing backend API service.
- Deferred authentication, search, location detection and reservation functionality to their respective development tasks.

### Evidence

- [Desktop landing page](../evidence/23-landing-page-desktop.png)
- [Mobile responsive landing page](../evidence/24-landing-page-mobile.png)
- [Frontend build and lint testing](../evidence/25-landing-page-build-test.png)

### Outcome

The initial public landing page was successfully implemented according to the existing Figma design, providing a responsive frontend foundation for future RescueBite features.

## 19 December 2026 – Dataset Collection and Preprocessing

### Objective

To identify, collect and preprocess a publicly available historical bakery sales dataset for the machine learning-based demand forecasting component of RescueBite.

### Implementation

- Identified the French Bakery Daily Sales dataset published on Kaggle by Matthieu Gimbert.
- Established a dedicated machine learning directory within the RescueBite repository.
- Configured an isolated Python virtual environment and installed the required machine learning libraries.
- Recorded installed dependencies in requirements.txt.
- Implemented a reusable preprocessing script using Python and Pandas.
- Corrected CSV formatting and converted date, quantity and price attributes into appropriate data types.
- Separated negative quantity records for further investigation.
- Aggregated transaction-level records into daily product-level sales quantities.

### Results

| Metric | Result |
|---|---|
| Original records | 234,005 |
| Cleaned records | 232,710 |
| Excluded records | 1,295 |
| Unique products | 149 |
| Daily product records | 29,202 |
| Total positive sales units | 362,189 |
| Dataset start date | 2 January 2021 |
| Dataset end date | 30 September 2022 |
| Data retention rate | 99.45% |

### Dataset Source

https://www.kaggle.com/datasets/matthieugimbert/french-bakery-daily-sales

### Design Decisions and Limitations

- The original dataset is preserved without modification.
- Negative quantity records are stored separately because their meaning requires further investigation.
- Historical sales quantities are used as a proxy for customer demand.
- The dataset does not contain production or unsold food quantities; therefore, actual food waste reduction cannot be directly measured.
- The dataset originates from France, which may limit its generalisability to Nepalese food businesses.
- Raw and processed datasets are excluded from GitHub pending licence verification.

### Evidence

- 26-dataset-source-identification.png
- 27-dataset-preprocessing-results.png

### Status

Dataset collection and initial preprocessing completed successfully. Exploratory data analysis and forecasting model development are the next stages.

## 19 December 2026 – Exploratory Data Analysis

### Objective

To investigate historical bakery sales patterns and identify relevant features for the proposed Random Forest Regression model.

### Implementation

- Developed a reusable exploratory data analysis script using Python, Pandas, Matplotlib and Seaborn.
- Analysed product-level sales quantities, monthly sales trends, weekday sales patterns, hourly sales distribution and historical daily sales.
- Implemented automated generation of five sales visualisations.

### Key Findings

- Sunday recorded the highest average daily sales of 919.77 units.
- Tuesday recorded the lowest average daily sales of 480.92 units.
- Saturday recorded an average daily sales quantity of 691.66 units.
- Average Sunday sales were approximately 91.25% higher than Tuesday sales.
- Observed weekday variations provide preliminary justification for including calendar-based features in the forecasting model.
- Traditional Baguette was identified as the highest-selling product, followed by Croissant and Pain au Chocolat.
- Substantial differences in product sales volumes support the selection of product-level forecasting.
- Monthly sales exhibited recurring peaks during July and August in 2021 and 2022.
- Observed monthly variations provide preliminary justification for including month-based features in the forecasting model.
- The findings indicate potential weekly and seasonal sales patterns, although their generalisability requires further evaluation.

### Limitations

The analysis represents historical positive sales quantities rather than actual customer demand or food waste quantities. Weekday averages are calculated using recorded trading days. Findings from the French bakery dataset may not directly represent Nepalese consumer purchasing behaviour.

### Evidence

- 28-exploratory-data-analysis-results.png
- Sales visualisations generated in ml/results/

### Status

Exploratory data analysis script executed successfully. Visualisation inspection and feature engineering are the next stages.

## 19 December 2026 – Forecasting Feature Engineering

### Objective

To transform daily product-level bakery sales records into a structured dataset suitable for Random Forest Regression.

### Implementation

- Developed a reusable feature engineering script.
- Generated calendar-based features, including weekday, day of month, month and weekend indicators.
- Generated historical sales lag features for one, seven and fourteen calendar days.
- Calculated historical seven-day average sales and available observation counts.
- Used only previous sales observations when constructing historical features to prevent temporal data leakage.
- Excluded records with insufficient historical observations.

### Results

| Metric | Result |
|---|---|
| Original daily product records | 29,202 |
| Forecasting records | 16,905 |
| Excluded records | 12,297 |
| Original product labels | 149 |
| Retained product labels | 95 |
| Record retention rate | 57.89% |
| Input features | 10 |
| Prediction target | Daily positive product sales quantity |
| Forecasting period | 16 January 2021 – 30 September 2022 |

### Limitations

Missing historical observations were not automatically replaced with zero. Consequently, the initial forecasting dataset excludes products and dates with insufficient recorded sales history. Model evaluation will therefore be conditional on eligible recorded sales days and will not represent the complete product catalogue.

### Evidence

- 29-feature-engineering-results.png

### Status

Feature engineering completed successfully. The forecasting dataset is ready for preliminary model training and evaluation.

## 19 December 2026 – Random Forest Regression Model Development and Evaluation

### Objective

To develop and evaluate an initial machine learning model capable of predicting daily product-level sales quantities using historical bakery sales data.

### Implementation

- Implemented a Random Forest Regression model using Scikit-learn.
- Applied one-hot encoding to categorical product identifiers.
- Incorporated calendar-based features, historical sales lag features and rolling average sales.
- Implemented a chronological 80:20 split based on unique recorded dates.
- Configured the Random Forest model with 200 decision trees, a maximum depth of 20, a minimum leaf sample size of 2 and a random seed of 42.
- Compared model performance against previous-day and historical average forecasting baselines.
- Evaluated forecasting performance using MAE, RMSE and R².
- Generated actual versus predicted sales visualisations and product-level evaluation results.
- Saved the trained model using Joblib.

### Evaluation Results

| Forecasting Method | MAE | RMSE | R² |
|---|---|---|---|
| Previous-day baseline | 6.7913 | 17.6209 | 0.8959 |
| Historical average baseline | 6.2190 | 17.2058 | 0.9007 |
| Random Forest Regression | 4.6713 | 11.7232 | 0.9539 |

### Key Findings

- Random Forest Regression achieved lower prediction errors than both baseline forecasting methods.
- The model reduced MAE by approximately 31.22% compared with the previous-day baseline.
- The model reduced MAE by approximately 24.89% compared with the historical average baseline.
- The achieved R² score of 0.9539 indicates that the model explained approximately 95.39% of the variance in the evaluated sales quantities.
- The results provide preliminary empirical support for the proposed forecasting approach.
- Random Forest reduced RMSE by approximately 33.47% compared with the previous-day baseline and 31.86% compared with the historical average baseline.
- The actual versus predicted sales visualisation for Traditional Baguette demonstrates that the model captures recurring sales fluctuations and broader historical trends.
- The model underestimated several extreme sales peaks, indicating opportunities for further feature engineering and model refinement.
- Seven product labels in the testing dataset were not present in the training dataset, highlighting the need for further investigation of unseen-product forecasting performance.

### Generated Outputs

- random_forest_model.joblib
- model_evaluation.csv
- forecast_predictions.csv
- product_evaluation.csv
- 06-model-comparison.png
- 07-actual-vs-predicted.png

### Limitations and Future Improvements

- Historical positive sales quantities are used as a proxy for customer demand.
- Evaluation is restricted to recorded sales days with sufficient historical observations.
- The forecasting dataset retains 95 of the original 149 product labels.
- Evaluation represents one-day-ahead forecasting using available historical observations rather than fixed-origin multi-day forecasting.
- The model has not undergone systematic hyperparameter optimisation or external validation.
- The dataset does not directly measure food waste or unsold inventory.
- Generalisability to Nepalese food businesses requires further investigation.
- Integration with the RescueBite backend and business dashboard remains future development work.

### Evidence

- 30-random-forest-training-and-evaluation.png
- 31-chronological-training-testing-split.png

### Status

Initial Random Forest Regression model training and evaluation completed successfully. The model outperformed both selected baseline methods in the preliminary experiment.

### Training and Testing Dataset

| Property | Result |
|---|---|
| Total forecasting records | 16,905 |
| Training records | 13,096 |
| Testing records | 3,809 |
| Training period | 16 January 2021 – 8 June 2022 |
| Testing period | 9 June 2022 – 30 September 2022 |
| Training record proportion | 77.47% |
| Testing record proportion | 22.53% |
| Unseen test product labels | 7 |

The dataset was divided chronologically using an 80:20 split of unique recorded dates. Consequently, the proportions of individual product records differ slightly from the intended date-based split. No dates overlap between the training and testing datasets.

### Evidence 34 – Authentication Database Implementation and Migration

**Date:** 23 December 2026

**Jira Task:** SCRUM-13 – Implement login and registration functionality

**Description:**

ASP.NET Core Identity was integrated into the RescueBite backend to establish the foundation for secure user authentication. A custom ApplicationUser model was implemented, and ApplicationDbContext was extended to support Identity entities.

The InitialIdentity migration was generated and successfully applied to the MySQL database using Entity Framework Core. Seven Identity tables and one migration history table were created.

Database verification was performed using SHOW TABLES, DESCRIBE AspNetUsers and a query against the migration history table. The results confirmed the successful creation of the authentication schema, including the custom FullName and CreatedAt fields, password hash storage and account lockout fields.

**Outcome:** The authentication database foundation was successfully implemented and verified, preparing the system for user registration, login and role-based authorisation.

**Evidence:** 34_identity_database_migration.png

### 23 December 2026 – Email Uniqueness and User Role Initialisation

- Implemented a unique database index on the `NormalizedEmail` field to strengthen duplicate email prevention.
- Generated and successfully applied the `EnforceUniqueEmail` Entity Framework Core migration to MySQL.
- Implemented automatic role initialisation using ASP.NET Core Identity's `RoleManager`.
- Configured the two supported application roles: Customer and FoodBusiness.
- Verified that both roles were successfully created in the `AspNetRoles` table.
- Tested repeated backend startup and confirmed that duplicate roles were not created.
- Successfully built and started the ASP.NET Core backend.

**Outcome:** The authentication database foundation and user role initialisation have been completed, establishing the basis for user registration, login and role-based authorisation.

**Evidence:** [Identity role seeding verification](../evidence/35_identity_role_seeding_verification.png)