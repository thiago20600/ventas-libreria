from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class RootPathMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request.scope["root_path"] = "/api/agendas"
        return await call_next(request)

