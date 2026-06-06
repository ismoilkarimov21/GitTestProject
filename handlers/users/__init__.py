from aiogram import Router
from .button_example import router as button_router

def setup_routers()->Router:
    from aiogram import Router
    main_router = Router()
    main_router.include_router(button_router)
    return  main_router