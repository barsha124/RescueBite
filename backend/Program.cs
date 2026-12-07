var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
builder.Services.AddControllers();
builder.Services.AddOpenApi();

// Configure CORS for the React frontend.
builder.Services.AddCors(options =>
{
    options.AddPolicy("RescueBiteFrontend", policy =>
    {
        policy.WithOrigins("http://localhost:5173")
              .AllowAnyHeader()
              .AllowAnyMethod();
    });
});

var app = builder.Build();

// Configure the HTTP request pipeline.
if (app.Environment.IsDevelopment())
{
    app.MapOpenApi();

    app.UseSwaggerUI(options =>
    {
        options.SwaggerEndpoint(
            "/openapi/v1.json",
            "RescueBite API v1"
        );
    });
}

app.UseHttpsRedirection();

app.UseRouting();

// Enable CORS for local development.
if (app.Environment.IsDevelopment())
{
    app.UseCors("RescueBiteFrontend");
}

app.UseAuthorization();

app.MapControllers();

app.Run();