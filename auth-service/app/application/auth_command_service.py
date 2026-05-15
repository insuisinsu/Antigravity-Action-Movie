from app.contracts.auth_contracts import (
    LoginUserCommand, LogoutUserCommand, RefreshAccessTokenCommand,
    UpdateUserRoleCommand, TokenPairView
)
from app.domain.auth_entities import CredentialStatus, RefreshToken
from app.ports.auth_ports import CredentialRepositoryPort, TokenRepositoryPort, TokenProviderPort
import uuid
from datetime import datetime, timedelta

class AuthCommandService:
    def __init__(
        self,
        credential_repo: CredentialRepositoryPort,
        token_repo: TokenRepositoryPort,
        token_provider: TokenProviderPort
    ):
        self.credential_repo = credential_repo
        self.token_repo = token_repo
        self.token_provider = token_provider

    async def login_user(self, command: LoginUserCommand) -> TokenPairView:
        cred = await self.credential_repo.get_by_user_id(command.user_id)
        if not cred or cred.status != CredentialStatus.ACTIVE:
            raise ValueError("Invalid credentials or deactivated account")
        
        # simplified password check (in real app, use bcrypt)
        if cred.password_hash != f"hash_{command.password_raw}":
            raise ValueError("Invalid credentials")

        access_token = await self.token_provider.generate_access_token(cred.user_id, cred.role)
        refresh_token_str = await self.token_provider.generate_refresh_token(cred.user_id)
        
        payload = await self.token_provider.decode_refresh_token(refresh_token_str)
        token_record = RefreshToken(
            token_id=payload["token_id"],
            user_id=cred.user_id,
            expires_at=datetime.utcnow() + timedelta(days=7)
        )
        await self.token_repo.save_refresh_token(token_record)

        return TokenPairView(access_token=access_token, refresh_token=refresh_token_str)

    async def logout_user(self, command: LogoutUserCommand) -> None:
        payload = await self.token_provider.decode_refresh_token(command.refresh_token)
        token_record = await self.token_repo.get_refresh_token(payload["token_id"])
        if token_record:
            token_record.revoked = True
            await self.token_repo.save_refresh_token(token_record)

    async def refresh_access_token(self, command: RefreshAccessTokenCommand) -> TokenPairView:
        payload = await self.token_provider.decode_refresh_token(command.refresh_token)
        token_record = await self.token_repo.get_refresh_token(payload["token_id"])
        
        if not token_record or token_record.revoked or token_record.expires_at < datetime.utcnow():
            raise ValueError("Invalid or revoked refresh token")

        cred = await self.credential_repo.get_by_user_id(token_record.user_id)
        if not cred or cred.status != CredentialStatus.ACTIVE:
            raise ValueError("Account is no longer active")

        new_access_token = await self.token_provider.generate_access_token(cred.user_id, cred.role)
        return TokenPairView(access_token=new_access_token, refresh_token=command.refresh_token)

    async def update_user_role(self, command: UpdateUserRoleCommand) -> None:
        cred = await self.credential_repo.get_by_user_id(command.user_id)
        if not cred:
            raise ValueError("Credential not found")
        cred.role = command.new_role
        await self.credential_repo.save(cred)
