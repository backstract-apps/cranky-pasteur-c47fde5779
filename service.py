from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_organizations(request: Request, db: Session):

    query = db.query(models.Organizations)

    organizations_all = query.all()
    organizations_all = (
        [new_data.to_dict() for new_data in organizations_all]
        if organizations_all
        else organizations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_all": organizations_all},
    }
    return res


async def get_organizations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Organizations)
    query = query.filter(and_(models.Organizations.id == id))

    organizations_one = query.first()

    organizations_one = (
        (
            organizations_one.to_dict()
            if hasattr(organizations_one, "to_dict")
            else vars(organizations_one)
        )
        if organizations_one
        else organizations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_one": organizations_one},
    }
    return res


async def post_organizations(
    request: Request,
    db: Session,
    raw_data: schemas.PostOrganizations,
):
    name: str = raw_data.name
    industry: str = raw_data.industry
    currency: str = raw_data.currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "currency": currency,
        "industry": industry,
        "created_at_dt": created_at_dt,
    }
    new_organizations = models.Organizations(**record_to_be_added)
    db.add(new_organizations)
    db.commit()
    # db.refresh(new_organizations)
    organizations_inserted_record = new_organizations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_inserted_record": organizations_inserted_record},
    }
    return res


async def put_organizations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOrganizationsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    industry: str = raw_data.industry
    currency: str = raw_data.currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Organizations)
    query = query.filter(and_(models.Organizations.id == id))
    organizations_edited_record = query.first()

    if organizations_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "currency": currency,
            "industry": industry,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(organizations_edited_record, key, value)

        db.commit()

        # db.refresh(organizations_edited_record)

        organizations_edited_record = (
            organizations_edited_record.to_dict()
            if hasattr(organizations_edited_record, "to_dict")
            else vars(organizations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_edited_record": organizations_edited_record},
    }
    return res


async def delete_organizations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Organizations)
    query = query.filter(and_(models.Organizations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        organizations_deleted = record_to_delete.to_dict()
    else:
        organizations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"organizations_deleted": organizations_deleted},
    }
    return res


async def get_leads(request: Request, db: Session):

    query = db.query(models.Leads)

    leads_all = query.all()
    leads_all = (
        [new_data.to_dict() for new_data in leads_all] if leads_all else leads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_all": leads_all},
    }
    return res


async def get_leads_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    leads_one = query.first()

    leads_one = (
        (leads_one.to_dict() if hasattr(leads_one, "to_dict") else vars(leads_one))
        if leads_one
        else leads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_one": leads_one},
    }
    return res


async def post_leads(
    request: Request,
    db: Session,
    raw_data: schemas.PostLeads,
):
    organization_id: Union[int, float] = raw_data.organization_id
    contact_name: str = raw_data.contact_name
    status: str = raw_data.status
    ai_score: Union[int, float] = raw_data.ai_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "ai_score": ai_score,
        "contact_name": contact_name,
        "created_at_dt": created_at_dt,
        "organization_id": organization_id,
    }
    new_leads = models.Leads(**record_to_be_added)
    db.add(new_leads)
    db.commit()
    # db.refresh(new_leads)
    leads_inserted_record = new_leads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_inserted_record": leads_inserted_record},
    }
    return res


async def put_leads_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLeadsId,
):
    id: Union[int, float] = raw_data.id
    organization_id: Union[int, float] = raw_data.organization_id
    contact_name: str = raw_data.contact_name
    status: str = raw_data.status
    ai_score: Union[int, float] = raw_data.ai_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))
    leads_edited_record = query.first()

    if leads_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "ai_score": ai_score,
            "contact_name": contact_name,
            "created_at_dt": created_at_dt,
            "organization_id": organization_id,
        }.items():
            setattr(leads_edited_record, key, value)

        db.commit()

        # db.refresh(leads_edited_record)

        leads_edited_record = (
            leads_edited_record.to_dict()
            if hasattr(leads_edited_record, "to_dict")
            else vars(leads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_edited_record": leads_edited_record},
    }
    return res


async def delete_leads_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leads_deleted = record_to_delete.to_dict()
    else:
        leads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_deleted": leads_deleted},
    }
    return res


async def get_products(request: Request, db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    organization_id: Union[int, float] = raw_data.organization_id
    sku: str = raw_data.sku
    name: str = raw_data.name
    price: float = raw_data.price
    stock_qty: Union[int, float] = raw_data.stock_qty

    record_to_be_added = {
        "sku": sku,
        "name": name,
        "price": price,
        "stock_qty": stock_qty,
        "organization_id": organization_id,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    # db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: Union[int, float] = raw_data.id
    organization_id: Union[int, float] = raw_data.organization_id
    sku: str = raw_data.sku
    name: str = raw_data.name
    price: float = raw_data.price
    stock_qty: Union[int, float] = raw_data.stock_qty

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "sku": sku,
            "name": name,
            "price": price,
            "stock_qty": stock_qty,
            "organization_id": organization_id,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()

        # db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def get_transactions(request: Request, db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactions,
):
    organization_id: Union[int, float] = raw_data.organization_id
    product_id: Union[int, float] = raw_data.product_id
    type: str = raw_data.type
    amount: float = raw_data.amount
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "type": type,
        "amount": amount,
        "product_id": product_id,
        "created_at_dt": created_at_dt,
        "organization_id": organization_id,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    # db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    organization_id: Union[int, float] = raw_data.organization_id
    product_id: Union[int, float] = raw_data.product_id
    type: str = raw_data.type
    amount: float = raw_data.amount
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "amount": amount,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
            "organization_id": organization_id,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        # db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    organization_id: Union[int, float] = raw_data.organization_id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
        "organization_id": organization_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    organization_id: Union[int, float] = raw_data.organization_id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
            "organization_id": organization_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res
