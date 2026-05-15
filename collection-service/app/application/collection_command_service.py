import uuid
from datetime import datetime
from app.contracts.collection_contracts import (
    CreateCollectionCommand, UpdateCollectionCommand, DeleteCollectionCommand,
    AddMovieToCollectionCommand, RemoveMovieFromCollectionCommand
)
from app.domain.collection_entities import Collection, CollectionItem
from app.ports.collection_ports import CollectionRepositoryPort, MovieValidationPort
from app.events.collection_events import CollectionEventPublisher

class CollectionCommandService:
    def __init__(
        self,
        repository: CollectionRepositoryPort,
        movie_validator: MovieValidationPort,
        event_publisher: CollectionEventPublisher
    ):
        self.repository = repository
        self.movie_validator = movie_validator
        self.event_publisher = event_publisher

    async def create_collection(self, command: CreateCollectionCommand) -> Collection:
        collection = Collection(
            collection_id=str(uuid.uuid4()),
            owner_id=command.owner_id,
            title=command.title,
            description=command.description,
            is_public=command.is_public
        )
        await self.repository.save(collection)
        await self.event_publisher.publish_collection_created_event({
            "collection_id": collection.collection_id,
            "owner_id": collection.owner_id
        })
        return collection

    async def update_collection(self, command: UpdateCollectionCommand) -> Collection:
        collection = await self.repository.get_by_id(command.collection_id)
        if not collection or collection.owner_id != command.owner_id:
            raise ValueError("Collection not found or unauthorized")

        if command.title is not None: collection.title = command.title
        if command.description is not None: collection.description = command.description
        if command.is_public is not None: collection.is_public = command.is_public

        await self.repository.save(collection)
        await self.event_publisher.publish_collection_updated_event({
            "collection_id": collection.collection_id
        })
        return collection

    async def delete_collection(self, command: DeleteCollectionCommand) -> None:
        collection = await self.repository.get_by_id(command.collection_id)
        if not collection or collection.owner_id != command.owner_id:
            raise ValueError("Collection not found or unauthorized")

        await self.repository.delete(command.collection_id)
        await self.event_publisher.publish_collection_deleted_event({
            "collection_id": command.collection_id
        })

    async def add_movie_to_collection(self, command: AddMovieToCollectionCommand) -> Collection:
        collection = await self.repository.get_by_id(command.collection_id)
        if not collection or collection.owner_id != command.owner_id:
            raise ValueError("Collection not found or unauthorized")

        # Validate movie exists
        movie_exists = await self.movie_validator.verify_movie_exists_for_collection(command.movie_id)
        if not movie_exists:
            raise ValueError("Movie does not exist")

        # Duplicate check
        if any(item.movie_id == command.movie_id for item in collection.items):
            raise ValueError("Movie already in collection")

        item = CollectionItem(movie_id=command.movie_id, added_at=datetime.utcnow().isoformat())
        collection.items.append(item)
        
        await self.repository.save(collection)
        await self.event_publisher.publish_collection_item_added_event({
            "collection_id": collection.collection_id,
            "movie_id": command.movie_id
        })
        return collection

    async def remove_movie_from_collection(self, command: RemoveMovieFromCollectionCommand) -> Collection:
        collection = await self.repository.get_by_id(command.collection_id)
        if not collection or collection.owner_id != command.owner_id:
            raise ValueError("Collection not found or unauthorized")

        collection.items = [item for item in collection.items if item.movie_id != command.movie_id]
        
        await self.repository.save(collection)
        await self.event_publisher.publish_collection_item_removed_event({
            "collection_id": collection.collection_id,
            "movie_id": command.movie_id
        })
        return collection
