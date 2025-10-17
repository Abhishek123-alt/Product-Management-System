import datetime
import pandas as pd
from fastapi.responses import StreamingResponse
from fastapi import HTTPException

from database_config import get_db
import logging


def add_category_view(payload):
    try:
        db = get_db()

        category = db['category'].find_one({"name": payload.get('name')})

        # check if category already exist or not
        if category:
            return {"status_code": 400, "message": "Category Already exist."}

        # if not then add the category into the Table
        db['category'].insert_one({"name": payload.get('name')})

        return {"status_code": 400, "message": "Category Added Successfully."}

    except Exception as e:
        logging.error(f"Error while Adding category ----> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")


def list_product_view():
    db = get_db()

    # list all the active products
    result = db['products'].find({"status": "active"})

    return dict(result)


def add_product_view(payload):
    try:
        db = get_db()

        # first verify the category
        category = db['category'].find_one({"_id": payload.get('category_id')})
        if not category:
            return {"status_code": 400, "message": "Category Does not found."}

        # check if the active product already exist or not
        product = db['products'].find_one({"name": payload.get('name'), "status": "active"})
        if product:
            return {"status_code": 400, "message": "Product Already found with the given name."}


        # else add the products
        db['products'].insert_one({"name": payload.get('name'), "description": payload.get('description'),
                                   "price": payload.get('price'), "category_id": payload.get('category_id'),
                                   "created_at": datetime.datetime.now(), "updated_at": datetime.datetime.now()})


        return {"status_code": 200, "message": "Product Added Successfully."}

    except Exception as e:
        logging.error(f"Error while Adding Product ----> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")


def update_product_view(payload):
    try:
        db = get_db()

        product = db['products'].find_one({"_id": payload.get('product_id')})

        # check if product exist or not.
        if not product:
            return {"status_code": 400, "message": "Product Not Found."}

        # verify the category
        category = db['category'].find_one({"_id": payload.get('category_id')})
        if not category:
            return {"status_code": 400, "message": "Category Does not found."}

        # update the product
        db['products'].update_one(payload)

        return {"status_code": 200, "message": "Product details updated successfully."}

    except Exception as e:
        logging.error(f"Error while Updating Product ----> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")


def delete_product_view(product_id):
    try:
        db = get_db()

        product = db['products'].find_one({"_id": product_id, "status": 'active'})

        if not product:
            return {"status_code": 404, "message": "No active product found to be delete."}

        # soft delete the record instead of hard delete
        db['products'].update_one({"status": "in_active"})

        return {"status_code": 200, "message": "Product delete successfully."}

    except Exception as e:
        logging.error(f"Error while deleting Product ----> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")

def search_product_view(search_value):

    try:
        db = get_db()

        product = db['products'].find_one({"name": search_value})

        # first check if the name matches or not
        if product:
            return dict(product)

        else:
            # then check if the description matches or not
            product = db['products'].find_one({"description": search_value})

            if product:
                return dict(product)

            else:
                return {"status_code": 400, "message": "No matching records found."}

    except Exception as e:
        logging.error(f"Error while searching Product ----> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")


def export_product_data_view():
    try:
        db = get_db()
        file_name = 'my_data.csv'
        data = {
            "name": [],
            "description": [],
            "price": [],
            "status": [],
            "created_at": [],
            "update_at": []
        }

        product_list = db['products'].find()

        for product in product_list:
            data.get('name').append(product.name)
            data.get('description').append(product.description)
            data.get('price').append(product.price)
            data.get('status').append(product.status)
            data.get('created_at').append(product.created_at)
            data.get('updated_at').append(product.updated_at)

        df = pd.DataFrame(data)

        df.to_csv(file_name, index=False)

        export_media_type = 'text/csv'
        export_headers = {
            "Content-Disposition": "attachment; filename={file_name}.csv".format(file_name=file_name)
        }
        return StreamingResponse(data, headers=export_headers, media_type=export_media_type)

    except Exception as e:
        logging.error(f"Error exporting the CSV File ----> {e}")
        return HTTPException(status_code=500, detail="Something went wrong. Please try again after some time.")


