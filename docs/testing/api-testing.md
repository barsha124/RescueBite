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