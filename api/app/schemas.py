from pydantic import BaseModel, ConfigDict


class TopicRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str
    title: str
    description: str


class SubjectRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str
    title: str
    category: str
    description: str
    icon: str
    topics: list[TopicRead]


class CurriculumRead(BaseModel):
    subjects: list[SubjectRead]
    total_subjects: int
    total_topics: int
    total_domains: int


class HealthRead(BaseModel):
    status: str
    service: str
