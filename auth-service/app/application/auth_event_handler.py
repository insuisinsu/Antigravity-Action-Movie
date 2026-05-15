from shared.contracts.event_envelope import EventEnvelope
from app.domain.auth_entities import Credential, CredentialStatus
from app.ports.auth_ports import CredentialRepositoryPort

class AuthEventHandler:
    def __init__(self, credential_repo: CredentialRepositoryPort):
        self.credential_repo = credential_repo

    async def create_credential_for_user(self, event: EventEnvelope) -> None:
        """
        Creates an authentication credential record when a new user account is announced.
        """
        payload = event.payload
        user_id = payload["user_id"]
        
        existing = await self.credential_repo.get_by_user_id(user_id)
        if existing:
            return # Idempotency check

        # For demo, default password is "password123"
        cred = Credential(
            user_id=user_id,
            password_hash="hash_password123",
            role="USER"
        )
        await self.credential_repo.save(cred)

    async def deactivate_credential(self, event: EventEnvelope) -> None:
        """
        Disables an authentication credential after the owning user account is deactivated.
        """
        payload = event.payload
        user_id = payload["user_id"]
        
        cred = await self.credential_repo.get_by_user_id(user_id)
        if cred:
            cred.status = CredentialStatus.DEACTIVATED
            await self.credential_repo.save(cred)
