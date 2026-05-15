from typing import Optional
from app.contracts.auth_contracts import (
    VerifyAccessTokenQuery, GetUserRoleQuery, ValidatePasswordQuery,
    IsTokenRevokedQuery, AuthContextView, RoleView, ValidationResult, RevocationResult
)
from app.ports.auth_ports import CredentialRepositoryPort, TokenRepositoryPort, TokenProviderPort

class AuthQueryService:
    def __init__(
        self,
        credential_repo: CredentialRepositoryPort,
        token_repo: TokenRepositoryPort,
        token_provider: TokenProviderPort
    ):
        self.credential_repo = credential_repo
        self.token_repo = token_repo
        self.token_provider = token_provider

    async def verify_access_token(self, query: VerifyAccessTokenQuery) -> AuthContextView:
        payload = await self.token_provider.verify_access_token(query.access_token)
        return AuthContextView(
            user_id=payload["user_id"],
            role=payload["role"]
        )

    async def get_user_role(self, query: GetUserRoleQuery) -> Optional[RoleView]:
        cred = await self.credential_repo.get_by_user_id(query.user_id)
        if not cred:
            return None
        return RoleView(role=cred.role)

    async def validate_password(self, query: ValidatePasswordQuery) -> ValidationResult:
        cred = await self.credential_repo.get_by_user_id(query.user_id)
        if not cred:
            return ValidationResult(is_valid=False)
        return ValidationResult(is_valid=(cred.password_hash == f"hash_{query.password_raw}"))

    async def is_token_revoked(self, query: IsTokenRevokedQuery) -> RevocationResult:
        token = await self.token_repo.get_refresh_token(query.token_id)
        if not token:
            return RevocationResult(is_revoked=True)
        return RevocationResult(is_revoked=token.revoked)
