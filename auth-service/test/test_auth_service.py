import pytest
from app.contracts.auth_contracts import LoginUserCommand, RefreshAccessTokenCommand
from app.ports.in_memory_auth_repos import InMemoryCredentialRepository, InMemoryTokenRepository
from app.application.auth_command_service import AuthCommandService
from app.application.auth_event_handler import AuthEventHandler
from app.domain.auth_entities import Credential, CredentialStatus, RefreshToken
from shared.contracts.event_envelope import EventEnvelope
import datetime

class MockTokenProvider:
    async def generate_access_token(self, u, r): return "access"
    async def generate_refresh_token(self, u): return "refresh"
    async def decode_refresh_token(self, t): return {"token_id": "t1"}

@pytest.mark.asyncio
async def test_login_success():
    cred_repo = InMemoryCredentialRepository()
    tok_repo = InMemoryTokenRepository()
    await cred_repo.save(Credential("u1", "hash_pw"))
    svc = AuthCommandService(cred_repo, tok_repo, MockTokenProvider())
    
    pair = await svc.login_user(LoginUserCommand("u1", "pw"))
    assert pair.access_token == "access"

@pytest.mark.asyncio
async def test_login_invalid():
    cred_repo = InMemoryCredentialRepository()
    tok_repo = InMemoryTokenRepository()
    await cred_repo.save(Credential("u1", "hash_pw"))
    svc = AuthCommandService(cred_repo, tok_repo, MockTokenProvider())
    
    with pytest.raises(ValueError):
        await svc.login_user(LoginUserCommand("u1", "wrong_pw"))

@pytest.mark.asyncio
async def test_auth_event_handler_idempotency():
    cred_repo = InMemoryCredentialRepository()
    handler = AuthEventHandler(cred_repo)
    ev = EventEnvelope("ev1", "UserCreated", datetime.datetime.utcnow(), "test", {"user_id": "u1"})
    
    await handler.create_credential_for_user(ev)
    assert len(cred_repo.credentials) == 1
    
    # Second time should be idempotent
    await handler.create_credential_for_user(ev)
    assert len(cred_repo.credentials) == 1
