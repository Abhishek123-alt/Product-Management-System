import datetime
import logging
import random

from fastapi import HTTPException

from celery_config import celery_app
from database_config import get_db

@celery_app.task
def add_bulk_products(count: int):

    try:
        db = get_db()

        # take the first category for adding products
        category = db['category'].find().limit(1)

        if not category:
            return {"status_code": 404, "message": "No category found. Please first add category"}

        for i in range(count):
            name = f"product_{i}"
            description = f"description for product {name}"
            price = random.choice(range(99,999))
            status = 'active'
            created_at = datetime.datetime.now()
            updated_at = datetime.datetime.now()

            db['products'].insert_one({"name": name, "description": description, "price": price,
                                       "status": status, "created_at":created_at, "updated_at": updated_at})

        return {"status_code": 200, "message": "Products Added successfully."}

    except Exception as e:
        logging.error(f"Error while Adding Products ----> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")



