import asyncio
from app.main import run_monitor
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import create_table, get_history
from app.diagnostics import run_diagnostics

async def monitor_loop():
    while True:
        await asyncio.to_thread(run_monitor)
        await asyncio.sleep(60)

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_table()

    monitoring_task = asyncio.create_task(monitor_loop())

    try:
        yield
    finally:
        monitoring_task.cancel()

        try:
            await monitoring_task
        except asyncio.CancelledError:
            pass

# Create FastAPI application
app = FastAPI(
    title="System Health Monitoring API",
    description="API for monitoring CPU, RAM and Disk usage",
    version="1.0.0",
    lifespan=lifespan
)

# Home endpoint
@app.get("/")
def home():

    return {
        "message": "System Health Monitoring API is running"
    }


# Health endpoint
@app.get("/health")
def health():

    return {
        "status": "running",
        "project": "System Health Monitoring"
    }


# Get monitoring history
@app.get("/history")
def history(limit: int = 10):

    records = get_history(limit)

    return {
        "total_records": len(records),

        "history": [
            {
                "id": row[0],
                "timestamp": row[1],
                "cpu_usage": row[2],
                "ram_usage": row[3],
                "disk_usage": row[4]
            }
            for row in records
        ]
    }

# Application diagnostics endpoint
@app.get("/diagnostics")
def diagnostics():

    return run_diagnostics()