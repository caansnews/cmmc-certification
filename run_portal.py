### Path to execute
### python run_portal.py

"""
Run Portal Script — Launches the full FastAPI backend with all routers.
"""

import uvicorn

# Ensure project root is in sys.path
BASE_DIR = None  # sys.path patch removed to prevent duplicate imports


if __name__ == "__main__":
    print("\n======================================")
    print("   CMMC Portal — Backend is Starting")
    print("======================================\n")
    print("Open your browser to:")
    print("  http://127.0.0.1:8000")
    print("  http://127.0.0.1:8000/docs  (Swagger UI)")
    print("  http://127.0.0.1:8000/redoc (ReDoc API Docs)")
    print("\nDashboards & reporting endpoints are available under:")
    print("  /dashboard")
    print("  /evidence")
    print("  /controls")
    print("  /policies")
    print("  /tasks")
    print("======================================\n")

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=False)
