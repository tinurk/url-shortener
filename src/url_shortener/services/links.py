import secrets
import string

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from url_shortener.models.models import Link
from url_shortener.repositories.links import LinkRepository
from url_shortener.schemas.links import LinkCreate

ALPHABET = string.ascii_letters + string.digits


def generate_code(length: int = 6) -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


class CodeAlreadyExists(Exception):
    pass


class LinkService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repository = LinkRepository(session)

    async def create_link(self, data: LinkCreate) -> Link:
        original_url = str(data.original_url)

        if data.code is None:
            for _ in range(5):
                code = generate_code()
                try:
                    return await self.repository.create(code=code, original_url=original_url)
                except IntegrityError:
                    await self.session.rollback()
            raise RuntimeError("Не удалось сгенерировать уникальный код")

        try:
            return await self.repository.create(code=data.code, original_url=original_url)
        except IntegrityError:
            await self.session.rollback()
            raise CodeAlreadyExists