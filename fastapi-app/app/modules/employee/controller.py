"""员工模块接口层（Controller）。"""

from typing import List

from fastapi import APIRouter

from app.core.response import Result
from app.modules.employee.schema import EmployeeCreateSchema
from app.modules.employee.service import EmployeeService

router = APIRouter(prefix="/employee")

@router.post("/add")
async def add(data: EmployeeCreateSchema):
    await EmployeeService.add(data)
    return Result.success()

@router.post("/add12")
async def add12(data: EmployeeCreateSchema):
    await EmployeeService.add(data)
    return Result.success()

@router.put("/update")
async def update(data: EmployeeCreateSchema):
    await EmployeeService.update(data)
    return Result.success()

@router.delete("/delete/{employee_id}")
async def delete(employee_id: int):
    await EmployeeService.delete(employee_id)
    return Result.success()


@router.delete("/deleteBatch")
async def delete_batch(ids: List[int]):
    await EmployeeService.delete_batch(ids)
    return Result.success()


@router.get("/selectById/{employee_id}")
async def select_one(employee_id: int):
    employee = await EmployeeService.select_one(employee_id)
    return Result.success(employee)


@router.get("/selectAll")
async def select_all(name: str = ""):
    employee_list = await EmployeeService.select_all(name)
    return Result.success(employee_list)


@router.get("/selectPage")
async def select_page(name: str = "", pageNum: int = 1, pageSize: int = 10):
    page = await EmployeeService.select_page(name, pageNum, pageSize)
    return Result.success(page)
