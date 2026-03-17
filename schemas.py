from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Organizations(BaseModel):
    name: Optional[str]=None
    industry: Optional[str]=None
    currency: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrganizations(BaseModel):
    name: Optional[str]=None
    industry: Optional[str]=None
    currency: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    sku: Optional[str]=None
    name: Optional[str]=None
    price: Optional[float]=None
    stock_qty: Optional[Union[int, float]]=None


class ReadProducts(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    sku: Optional[str]=None
    name: Optional[str]=None
    price: Optional[float]=None
    stock_qty: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    contact_name: Optional[str]=None
    status: Optional[str]=None
    ai_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadLeads(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    contact_name: Optional[str]=None
    status: Optional[str]=None
    ai_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostOrganizations(BaseModel):
    name: Optional[str]=None
    industry: Optional[str]=None
    currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrganizationsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    industry: Optional[str]=None
    currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeads(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    contact_name: Optional[str]=None
    status: Optional[str]=None
    ai_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeadsId(BaseModel):
    id: Union[int, float] = Field(...)
    organization_id: Optional[Union[int, float]]=None
    contact_name: Optional[str]=None
    status: Optional[str]=None
    ai_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    sku: Optional[str]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    stock_qty: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    organization_id: Optional[Union[int, float]]=None
    sku: Optional[str]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    stock_qty: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    organization_id: Optional[Union[int, float]]=None
    product_id: Optional[Union[int, float]]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    organization_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetOrganizationsIdQueryParams(BaseModel):
    """Query parameter validation for get_organizations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrganizationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_organizations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeadsIdQueryParams(BaseModel):
    """Query parameter validation for get_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeadsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
