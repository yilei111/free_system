"""认证通用能力：登录、修改密码。"""

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict

from app.core.exceptions import CustomException
from app.core.response import Result
from app.modules.employee.model import Employee

router = APIRouter()


class AccountSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int = None
    username: str = None
    password: str = None
    newPassword: str = None
    role: str = None
    name: str = None
    avatar: str = None


@router.post("/login")
async def login(account: AccountSchema):
    if account.role == '管理员':
        employee = await Employee.get_or_none(username=account.username)
        if employee is None:
            raise CustomException("账号或密码错误")
        if employee.password != account.password:
            raise CustomException("账号或密码错误")
        account = AccountSchema.model_validate(employee)
    return Result.success(account)


@router.put("/updatePassword")
async def update_password(account: AccountSchema):
    if account.role == '管理员':
        employee = await Employee.get_or_none(id=account.id)
        if employee is None:
            raise CustomException("未找到用户")
        if employee.password != account.password:
            raise CustomException("原密码错误")
        if employee.password == account.newPassword:
            raise CustomException("新密码不能原密码跟相同")
        await Employee.filter(id=employee.id).update(password=account.newPassword)
    return Result.success(account)
