using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using RescueBite.Api.Data;

namespace RescueBite.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
public class HealthController : ControllerBase
{
    private readonly ApplicationDbContext _context;

    public HealthController(ApplicationDbContext context)
    {
        _context = context;
    }

    [HttpGet]
    public async Task<IActionResult> Get()
    {
        bool databaseConnected =
            await _context.Database.CanConnectAsync();

        if (!databaseConnected)
        {
            return StatusCode(503, new
            {
                application = "RescueBite",
                status = "Unhealthy",
                message = "Database connection failed",
                database = "Disconnected",
                timestamp = DateTime.UtcNow
            });
        }

        return Ok(new
        {
            application = "RescueBite",
            status = "Healthy",
            message = "RescueBite API is running successfully",
            database = "Connected",
            timestamp = DateTime.UtcNow
        });
    }
}