from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, selectinload, sessionmaker

from app.catalog import seed_curriculum
from app.database import SessionLocal, get_session
from app.models import Subject, Topic
from app.schemas import CurriculumRead, HealthRead


def create_app(session_factory: sessionmaker[Session] = SessionLocal) -> FastAPI:
    @asynccontextmanager
    async def lifespan(_: FastAPI):
        with session_factory() as session:
            seed_curriculum(session)
        yield

    application = FastAPI(
        title="AI Tena API",
        description="Health-sciences curriculum API for AI Tena.",
        version="0.1.0",
        lifespan=lifespan,
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173"],
        allow_credentials=False,
        allow_methods=["GET"],
        allow_headers=["*"],
    )

    def session_dependency():
        with session_factory() as session:
            yield session

    application.dependency_overrides[get_session] = session_dependency

    @application.get("/api/v1/health", response_model=HealthRead, tags=["system"])
    def health() -> HealthRead:
        return HealthRead(status="ok", service="ai-tena-api")

    @application.get(
        "/api/v1/curriculum",
        response_model=CurriculumRead,
        tags=["curriculum"],
    )
    def read_curriculum(
        search: str | None = Query(default=None, max_length=100),
        category: str | None = Query(default=None, max_length=80),
        session: Session = Depends(get_session),
    ) -> CurriculumRead:
        statement = select(Subject).options(selectinload(Subject.topics))
        if category:
            statement = statement.where(Subject.category == category)

        normalized_search = (search or "").strip()
        if normalized_search:
            pattern = f"%{normalized_search}%"
            statement = statement.outerjoin(Topic).where(
                or_(
                    Subject.title.ilike(pattern),
                    Subject.description.ilike(pattern),
                    Topic.title.ilike(pattern),
                    Topic.description.ilike(pattern),
                )
            ).distinct()

        subjects = list(session.scalars(statement.order_by(Subject.title)).unique())
        if normalized_search:
            needle = normalized_search.casefold()
            for subject in subjects:
                subject_matches = needle in subject.title.casefold() or needle in subject.description.casefold()
                if not subject_matches:
                    subject.topics = [
                        topic for topic in subject.topics
                        if needle in topic.title.casefold() or needle in topic.description.casefold()
                    ]

        return CurriculumRead(
            subjects=subjects,
            total_subjects=len(subjects),
            total_topics=sum(len(subject.topics) for subject in subjects),
            total_domains=session.scalar(select(func.count(func.distinct(Subject.category)))) or 0,
        )

    return application


app = create_app()
