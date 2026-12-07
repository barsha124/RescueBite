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