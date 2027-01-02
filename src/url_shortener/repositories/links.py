from sqlalchemy.ext.asyncio import AsyncSession

from url_shortener.models.models import Link


class LinkRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, code: str, original_url: str) -> Link:
        link = Link(code=code, original_url=original_url)
        self.session.add(link)
        await self.session.commit()
        await self.session.refresh(link)
        return link
