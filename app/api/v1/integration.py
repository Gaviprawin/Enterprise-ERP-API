from fastapi import APIRouter

from app.integrations.external_api import integration


router = APIRouter(
    prefix="/integrations",
    tags=["Third Party Integration"]
)


@router.get("/posts")
def get_posts():
    return integration.get_posts()


@router.get("/posts/{post_id}")
def get_post(
    post_id: int
):
    return integration.get_post(post_id)