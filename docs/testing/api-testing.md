# RescueBite — API Testing Documentation

## 1. Introduction

This document records the API testing activities performed throughout the development of RescueBite. The purpose of API testing is to verify backend functionality, request handling, response accuracy and communication between system components.

This document will be updated continuously as new API endpoints are implemented.

## 2. API Testing Tool

### 2.1 Swagger UI

Swagger UI has been selected as the primary manual API testing tool for RescueBite. It provides an interactive browser-based interface for exploring, documenting and testing REST API endpoints.

### 2.2 Reasons for Selecting Swagger

- Integration with ASP.NET Core.
- Interactive API documentation.
- Ability to execute HTTP requests directly from the browser.
- Inspection of HTTP status codes, response bodies and headers.
- Automatic documentation of API endpoints through OpenAPI.
- Reduced need for additional API testing applications.

Swagger UI was selected instead of Postman for initial manual API testing.

## 3. Testing Environment

| Component | Details |
|---|---|
| Project | RescueBite |
| Operating system | macOS |
| Backend framework | ASP.NET Core .NET 10 |
| Programming language | C# |
| API architecture | REST |
| API testing tool | Swagger UI |
| API specification | OpenAPI 3.1 |
| Web server | Kestrel |
| Base URL | http://localhost:5222 |
| Swagger URL | http://localhost:5222/swagger/index.html |
| Testing type | Manual API testing |

## 4. Test Case 001 — Initial Backend API Testing

### 4.1 Test Objective

Verify that the ASP.NET Core backend and Swagger UI are functioning correctly using the default WeatherForecast endpoint before implementing RescueBite-specific functionality.

### 4.2 Test Case Details

| Field | Details |
|---|---|
| Test case ID | API-TC-001 |
| Jira reference | SCRUM-8 |
| Test date | 7 December 2026 |
| Endpoint | /WeatherForecast |
| HTTP method | GET |
| Request parameters | None |
| Expected status code | 200 OK |
| Expected response | JSON array containing sample weather data |
| Actual status code | 200 OK |
| Actual response | JSON-formatted sample weather data |
| Test status | Passed |

### 4.3 Testing Procedure

1. Start the ASP.NET Core backend using the dotnet run command.
2. Open Swagger UI in the browser.
3. Expand the GET /WeatherForecast endpoint.
4. Select Try it out.
5. Click Execute.
6. Inspect the HTTP status code.
7. Verify the response body and response headers.
8. Capture screenshot evidence.

### 4.4 Test Result

The endpoint successfully returned an HTTP 200 OK response containing sample weather data in JSON format.

This confirmed that the backend was operational and Swagger UI was capable of executing HTTP requests and displaying server responses.

The generated weather data was demonstration data and was not intended to represent actual weather conditions.

### 4.5 Screenshot Evidence

![Initial Swagger API Test](../evidence/13-swagger-initial-api-test.png)

## 5. Test Case 002 — RescueBite Health API Testing

### 5.1 Test Objective

Verify that the custom RescueBite health-check endpoint is accessible and returns the expected application status.

### 5.2 Implementation Overview

The default WeatherForecast controller and model were removed and replaced with a custom HealthController.

The health endpoint was implemented to verify backend availability before introducing database connectivity and more complex business functionalities.

### 5.3 Test Case Details

| Field | Details |
|---|---|
| Test case ID | API-TC-002 |
| Jira reference | SCRUM-10 |
| Test date | 7 December 2026 |
| Endpoint | /api/Health |
| HTTP method | GET |
| Request parameters | None |
| Expected status code | 200 OK |
| Expected response | Application name, health status, message and UTC timestamp |
| Actual status code | 200 OK |
| Actual health status | Healthy |
| Response format | application/json |
| Test status | Passed |

### 5.4 Testing Procedure

1. Create HealthController.cs inside the Controllers directory.
2. Build the ASP.NET Core backend.
3. Start the backend server.
4. Open Swagger UI.
5. Expand the GET /api/Health endpoint.
6. Select Try it out.
7. Click Execute.
8. Verify the HTTP status code and JSON response.
9. Capture screenshot evidence.

### 5.5 Actual API Response

```json
{
  "application": "RescueBite",
  "status": "Healthy",
  "message": "RescueBite API is running successfully",
  "timestamp": "2026-12-07T12:32:31.453015Z"
}
```

### 5.6 Test Result

The RescueBite health endpoint successfully returned an HTTP 200 OK response with the expected application name, health status, confirmation message and UTC timestamp.

This confirmed that the custom controller, API routing and JSON response serialization were functioning correctly.

The current health endpoint verifies API availability only. MySQL database connectivity and AI service availability have not yet been tested.

### 5.7 Screenshot Evidence

![RescueBite Health API Test](../evidence/14-rescuebite-health-api-test.png)

## 6. API Testing Summary

| Test case ID | Endpoint | Expected result | Actual result | Status |
|---|---|---|---|---|
| API-TC-001 | GET /WeatherForecast | 200 OK | 200 OK | Passed |
| API-TC-002 | GET /api/Health | 200 OK | 200 OK | Passed |

- Total tests executed: 2
- Tests passed: 2
- Tests failed: 0
- Pass rate: 100%

## 7. Future API Testing

Additional API testing will be conducted as the following functionalities are developed:

- Customer and food business registration.
- User authentication and authorization.
- Surplus food listing management.
- Location-aware

## Test Case 003 — CORS Configuration Regression Testing

| Field | Details |
|---|---|
| Test case ID | API-TC-003 |
| Jira reference | SCRUM-11 |
| Test date | 7 December 2026 |
| Test objective | Verify existing API functionality after configuring CORS |
| Endpoint | /api/Health |
| HTTP method | GET |
| Expected status code | 200 OK |
| Actual status code | 200 OK |
| Actual response | RescueBite API is running successfully with Healthy status |
| Test status | Passed |

### Conclusion

The existing health-check endpoint continued to function successfully after the CORS configuration was introduced. No regression was observed in the tested endpoint.

Cross-origin communication between React and ASP.NET Core requires separate integration testing.

### Screenshot Evidence

![Swagger CORS Regression Test](../evidence/15-swagger-cors-regression-test.png)

## Test Case 004 — Frontend and Backend Integration

| Field | Details |
|---|---|
| Test case ID | API-TC-004 |
| Jira reference | SCRUM-11 |
| Test date | 7 December 2026 |
| Test type | Integration testing |
| Test objective | Verify communication between the React frontend and ASP.NET Core backend |
| Frontend URL | http://localhost:5173 |
| Backend URL | http://localhost:5222 |
| Endpoint | GET /api/Health |
| Expected result | React successfully retrieves and displays the backend health status |
| Actual result | Backend Connected message displayed with application name, Healthy status, response message and timestamp |
| Test status | Passed |

### Conclusion

The React frontend successfully communicated with the ASP.NET Core REST API using the Fetch API. The configured CORS policy permitted cross-origin communication between the frontend and backend development servers.

The backend URL was configured using a Vite environment variable, while API communication was implemented through a reusable service module to improve maintainability.

### Screenshot Evidence

![Successful Frontend and Backend Integration](../evidence/16-frontend-backend-integration-success.png)

## Test Case 005 — Backend Connection Failure

| Field | Details |
|---|---|
| Test case ID | API-TC-005 |
| Jira reference | SCRUM-11 |
| Test date | 7 December 2026 |
| Test type | Negative integration testing |
| Test objective | Verify frontend error handling when the backend server is unavailable |
| Frontend URL | http://localhost:5173 |
| Backend URL | http://localhost:5222 |
| Endpoint | GET /api/Health |
| Preconditions | Frontend running and backend server stopped |
| Expected result | Frontend displays a connection error without crashing |
| Actual result | Connection failed: Failed to fetch |
| Test status | Passed |

### Test Procedure

1. Start the React frontend and ASP.NET Core backend.
2. Verify successful communication between both applications.
3. Stop the backend server using Control + C.
4. Refresh the frontend webpage.
5. Observe the displayed error message.

### Conclusion

The React frontend successfully handled the unavailable backend server by displaying an appropriate connection error instead of crashing. This verified the effectiveness of the implemented error-handling mechanism for backend connection failures.

### Screenshot Evidence

![Backend Connection Failure Test](../evidence/17-frontend-backend-integration-failure.png)

## API-TC-006 — Backend Database Connectivity Test

| Field | Details |
|---|---|
| Jira Task | SCRUM-9 |
| Test Date | 12 December 2026 |
| Test Type | Integration Testing |
| Testing Tool | Swagger UI |
| Endpoint | GET /api/Health |
| Expected Status Code | 200 OK |
| Actual Status Code | 200 OK |
| Expected Database Status | Connected |
| Actual Database Status | Connected |
| Test Result | Passed |

### Conclusion

The ASP.NET Core backend successfully established a connection with the RescueBite MySQL database using Entity Framework Core. Database connectivity was verified through the existing Health API endpoint using `CanConnectAsync()`.

### Evidence

[Swagger Database Connection Success](../evidence/22-swagger-database-connection-success.png)