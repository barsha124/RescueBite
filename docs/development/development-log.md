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