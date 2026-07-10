from starlette.middleware.base import BaseHTTPMiddleware

from app.core.metrics import metrics


class MetricsMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):

        metrics.request()

        try:

            response = await call_next(request)

            metrics.success()

            return response

        except Exception:

            metrics.failed()

            raise