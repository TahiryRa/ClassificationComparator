"""
Health check and monitoring utilities for production deployment.
"""
import sys
import time
from typing import Dict, Any, Optional
from datetime import datetime
import platform

try:
    import psutil
    _psutil_available = True
except ImportError:
    _psutil_available = False


class HealthCheck:
    """Health check utilities for monitoring application status."""

    @staticmethod
    def check_system_resources() -> Dict[str, Any]:
        """Check system resources (CPU, memory, disk)."""
        if not _psutil_available:
            return {"error": "psutil not available", "message": "Install psutil for resource monitoring"}
        
        try:
            return {
                "cpu_percent": psutil.cpu_percent(interval=1),
                "memory_percent": psutil.virtual_memory().percent,
                "memory_available_mb": psutil.virtual_memory().available / (1024 * 1024),
                "disk_percent": psutil.disk_usage('/').percent,
                "disk_free_gb": psutil.disk_usage('/').free / (1024 * 1024 * 1024)
            }
        except Exception as e:
            return {"error": str(e)}

    @staticmethod
    def check_dependencies() -> Dict[str, bool]:
        """Check if critical dependencies are available."""
        dependencies = {
            "sklearn": False,
            "pandas": False,
            "numpy": False,
            "streamlit": False,
            "torch": False,
            "xgboost": False,
            "lightgbm": False,
            "catboost": False
        }

        for dep in dependencies:
            try:
                __import__(dep)
                dependencies[dep] = True
            except ImportError:
                dependencies[dep] = False

        return dependencies

    @staticmethod
    def get_system_info() -> Dict[str, Any]:
        """Get system information."""
        return {
            "platform": platform.system(),
            "platform_release": platform.release(),
            "platform_version": platform.version(),
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "python_version": sys.version.split()[0],
            "python_implementation": platform.python_implementation()
        }

    @staticmethod
    def get_health_status() -> Dict[str, Any]:
        """Get comprehensive health status."""
        try:
            resources = HealthCheck.check_system_resources()
            dependencies = HealthCheck.check_dependencies()
            system_info = HealthCheck.get_system_info()

            # Determine overall health (lenient if psutil not available)
            if _psutil_available and "error" not in resources:
                is_healthy = all([
                    resources.get("cpu_percent", 0) < 90,
                    resources.get("memory_percent", 0) < 90,
                    resources.get("disk_percent", 0) < 90,
                    all(dependencies.values())
                ])
            else:
                # If psutil not available, just check dependencies
                is_healthy = all(dependencies.values())

            uptime = 0
            if _psutil_available:
                try:
                    uptime = time.time() - psutil.boot_time()
                except Exception:
                    pass

            return {
                "status": "healthy" if is_healthy else "degraded",
                "timestamp": datetime.utcnow().isoformat(),
                "uptime_seconds": uptime,
                "resources": resources,
                "dependencies": dependencies,
                "system": system_info,
                "checks": {
                    "cpu_ok": resources.get("cpu_percent", 0) < 90 if _psutil_available else True,
                    "memory_ok": resources.get("memory_percent", 0) < 90 if _psutil_available else True,
                    "disk_ok": resources.get("disk_percent", 0) < 90 if _psutil_available else True,
                    "dependencies_ok": all(dependencies.values())
                }
            }
        except Exception as e:
            return {
                "status": "error",
                "timestamp": datetime.utcnow().isoformat(),
                "error": str(e)
            }


def main():
    """Run health check from command line."""
    import json

    health_status = HealthCheck.get_health_status()
    print(json.dumps(health_status, indent=2))

    # Exit with appropriate code
    if health_status["status"] == "healthy":
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
