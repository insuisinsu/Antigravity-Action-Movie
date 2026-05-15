from typing import Optional
from app.domain.auth_entities import Credential, RefreshToken
from app.ports.auth_ports import CredentialRepositoryPort, TokenRepositoryPort

class InMemoryCredentialRepository(CredentialRepositoryPort):
    def __init__(self):
        self.credentials = {}

    async def save(self, credential: Credential) -> None:
        self.credentials[credential.user_id] = credential

    async def get_by_user_id(self, user_id: str) -> Optional[Credential]:
        return self.credentials.get(user_id)

class InMemoryTokenRepository(TokenRepositoryPort):
    def __init__(self):
        self.tokens = {}

    async def save_refresh_token(self, token: RefreshToken) -> None:
        self.tokens[token.token_id] = token

    async def get_refresh_token(self, token_id: str) -> Optional[RefreshToken]:
        return self.tokens.get(token_id)
