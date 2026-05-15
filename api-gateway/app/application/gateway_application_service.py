from shared.contexts.auth_context import AuthContext
from shared.contexts.request_context import RequestContext

class GatewayApplicationService:
    def __init__(self, auth_verification_port):
        self.auth_verification_port = auth_verification_port

    async def route_request(self, client_request: dict) -> dict:
        return {"status": "routed", "target": client_request.get("path")}

    async def authenticate_request(self, authorization_header: str) -> AuthContext:
        token = authorization_header.replace("Bearer ", "")
        payload = await self.auth_verification_port.verify_access_token_for_gateway({"access_token": token})
        return AuthContext(user_id=payload["user_id"], role=payload["role"])

    async def authorize_request(self, auth_context: AuthContext, access_policy: dict) -> dict:
        required_role = access_policy.get("required_role")
        if required_role and auth_context.role != required_role:
            return {"allowed": False, "reason": "Insufficient role"}
        return {"allowed": True}

    async def enrich_request_context(self, routed_request: dict, auth_context: AuthContext, request_context: RequestContext) -> dict:
        routed_request["x-internal-user-id"] = auth_context.user_id if auth_context else None
        routed_request["x-internal-role"] = auth_context.role if auth_context else None
        routed_request["x-request-id"] = request_context.request_id
        return routed_request

    async def apply_rate_limit(self, client_identity: dict, route_policy: dict) -> dict:
        return {"allowed": True}

    async def normalize_error_response(self, downstream_error: dict) -> dict:
        return {"error": "Gateway Error", "details": downstream_error}

    async def write_access_log(self, request_context: RequestContext, response_context: dict) -> None:
        pass
