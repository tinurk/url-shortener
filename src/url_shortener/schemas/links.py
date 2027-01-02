from pydantic import HttpUrl, Field, ConfigDict, BaseModel


class BaseLink(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)


class LinkCreate(BaseLink):
    original_url: HttpUrl
    code: str | None = Field(
        None,
        min_length=3,
        max_length=32,
        pattern=r"^[A-Za-z0-9_-]+$"
    )

class LinkRead(BaseLink):
    model_config = ConfigDict(from_attributes=True)

    id: int
    code: str
    original_url: HttpUrl