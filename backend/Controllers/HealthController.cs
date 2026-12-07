using Microsoft.AspNetCore.Mvc;

namespace RescueBite.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
public class HealthController : ControllerBase
{
    [HttpGet]
    public IActionResult Get()
    {
        return Ok(new
        {
            application = "RescueBite",
            status = "Healthy",
            message = "RescueBite API is running successfully",
            timestamp = DateTime.UtcNow
        });
    }
}