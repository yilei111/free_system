"""员工模块业务逻辑层（Service）。"""

from typing import List

from app.core.exceptions import CustomException
from app.core.response import PageInfo
from app.modules.employee.model import Employee
from app.modules.employee.schema import EmployeeSchema, EmployeeCreateSchema


class EmployeeService:
    @staticmethod
    async def add(data: EmployeeCreateSchema):
        employee = await Employee.get_or_none(username=data.username)
        if employee is not None:
            raise CustomException("账号重复")
        if data.name is None:
            data.name = data.username
        if data.password is None:
            data.password = "admin"
        create_data = data.model_dump(exclude_unset=True, exclude={"id"})
        create_data["role"] = "管理员"
        await Employee.create(**create_data)

    @staticmethod
    async def update(data: EmployeeCreateSchema):
        update_data = data.model_dump(exclude_unset=True, exclude={"id"})
        await Employee.filter(id=data.id).update(**update_data)

    @staticmethod
    async def delete(employee_id: int):
        await Employee.filter(id=employee_id).delete()

    @staticmethod
    async def delete_batch(ids: List[int]):
        await Employee.filter(id__in=ids).delete()

    @staticmethod
    async def select_one(employee_id: int):
        return await Employee.get_or_none(id=employee_id)

    @staticmethod
    async def select_all(name: str = ""):
        return await Employee.filter(name__contains=name)

    @staticmethod
    async def select_page(name: str = "", page_num: int = 1, page_size: int = 10):
        query = Employee.filter(name__contains=name)
        employee_list = await query.offset((page_num - 1) * page_size).limit(page_size)
        employee_list = [EmployeeSchema.model_validate(e).model_dump() for e in employee_list]
        total = await query.count()
        return PageInfo(total=total, list=employee_list)
