from fastapi import APIRouter
from data.reviews_API import (all_reviews, create_review,
                              ReviewIN, ReviewOUT,
                              update_review, delete_review)


router = APIRouter(tags=["reviews"])    # делим /docs на темы



@router.get("/reviews")
def get_all_reviews():
    return all_reviews()


@router.post("/reviews", response_model=ReviewOUT, status_code=201)
def post_create_review(body: ReviewIN):
    return create_review(body)



@router.put("/reviews/{review_id}")
def put_update_review(review_id: int, body: ReviewIN):
    return update_review(review_id, body)



@router.delete("/reviews/{review_id}", status_code=204)
def delete_one_review(review_id: int):
    return delete_review(review_id)