from fastapi import Depends
from products.schemas import AddCategory, Response, AddProduct, UpdateProduct
from products.views import add_category_view, add_product_view, update_product_view, list_product_view, \
    delete_product_view, search_product_view, export_product_data_view
from routers import APIRouter
from users.views import get_current_user
from .tasks import add_bulk_products


router = APIRouter(dependencies=[Depends(get_current_user)])


@router.post('/add_category', response_model=Response)
async def add_category(payload: AddCategory):
    return add_category_view(payload)

@router.get('/list_product')
async def add_product():
    return list_product_view()

@router.post('/add_product', response_model=Response)
async def add_product(payload: AddProduct):
    return add_product_view(payload)

@router.patch('/update_product', response_model=Response)
async def update_product(payload: UpdateProduct):
    return update_product_view(payload)


@router.delete('/delete_product/{product_id}', response_model=Response)
async def delete_product(product_id: str):
    return delete_product_view(product_id)


@router.get('/search_product/{search_value}', response_model=Response)
async def search_product(search_value: str):
    return search_product_view(search_value)

@router.post('/add_bulk_product')
async def add_bulk_product(count: int):

    task = add_bulk_products.delay(count)
    return {"message": "Products added successfully", "task_id": task.id}


@router.post('/export_product_data')
async def export_product_data():
    return export_product_data_view()